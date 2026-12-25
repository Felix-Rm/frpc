import asyncio
import sys

from .client_codec import Codec as ClientCodec
from .client_types import Alternative, EnumType, StructType as ClientStruct
from .client_config import ErrorType, ResultError, alternative_index, alternative_value, make_alternative, make_error_api_not_bound, make_error_buffer_busy, make_result, MessageBufferType, NativeAsyncType, ResultSourceType, result_to_native_async
from .client_connector import Connector as ClientConnector
from .client_handlers import ClientHandlers
from .client_outbound_api import OutboundApi as ClientOutbound
from .server_codec import Codec as ServerCodec
from .server_config import make_result as make_server_result
from .server_config import MessageBufferType as server_message_buffer_type
from .server_config import NativeAsyncType as server_native_async_type
from .server_config import ResultSourceType as server_result_source_type
from .server_config import result_to_native_async as server_result_to_native_async
from .server_connector import Connector as ServerConnector
from .server_handlers import ServerHandlers
from .server_outbound_api import OutboundApi as ServerOutbound

fails = 0
client_conn: ClientConnector | None = None
server_conn: ServerConnector | None = None
client_inbox = bytearray()
server_inbox = bytearray()


class WriteWait:
    def __init__(self) -> None:
        self.pending = False
        self.size = 0
        self.source: ResultSourceType[int] | server_result_source_type[int] | None = None


client_write_wait = WriteWait()
server_write_wait = WriteWait()


def check(ok: bool, msg: str) -> None:
    global fails
    if not ok:
        print(f"FAIL {msg}", file=sys.stderr)
        fails += 1


def same_text(value: str | None, text: str) -> bool:
    return value == text


def list_texts(value: list[str]) -> list[str]:
    return list(value)


def push_client_inbox() -> None:
    if client_conn is None or not client_inbox:
        return
    incoming = MessageBufferType()
    incoming.resize(len(client_inbox))
    view = incoming.view(0, len(client_inbox))
    for i, byte in enumerate(client_inbox):
        view[i] = byte
    n = client_conn.receive_data(incoming.const_view(0, len(incoming)))
    if n:
        del client_inbox[:n]


def push_server_inbox() -> None:
    if server_conn is None or not server_inbox:
        return
    incoming = server_message_buffer_type()
    incoming.resize(len(server_inbox))
    view = incoming.view(0, len(server_inbox))
    for i, byte in enumerate(server_inbox):
        view[i] = byte
    n = server_conn.receive_data(incoming.const_view(0, len(incoming)))
    if n:
        del server_inbox[:n]


def client_write(span: MessageBufferType.ConstViewType) -> NativeAsyncType[int]:
    parts = make_result()
    server_inbox.extend(bytes(span.data()))
    client_write_wait.pending = True
    client_write_wait.size = len(span)
    client_write_wait.source = parts.source
    return result_to_native_async(parts.sink)


def server_write(span: server_message_buffer_type.ConstViewType) -> server_native_async_type[int]:
    parts = make_server_result()
    client_inbox.extend(bytes(span.data()))
    server_write_wait.pending = True
    server_write_wait.size = len(span)
    server_write_wait.source = parts.source
    return server_result_to_native_async(parts.sink)


def resume_transport() -> None:
    if client_write_wait.pending and client_write_wait.source is not None:
        client_write_wait.pending = False
        client_write_wait.source.set_value(client_write_wait.size)
        push_server_inbox()
    if server_write_wait.pending and server_write_wait.source is not None:
        server_write_wait.pending = False
        server_write_wait.source.set_value(server_write_wait.size)
        push_client_inbox()
    push_client_inbox()
    push_server_inbox()


async def complete[T](sink: NativeAsyncType[T] | server_native_async_type[T]) -> T | None:
    task = asyncio.create_task(_await_sink(sink))
    for _ in range(10000):
        if task.done():
            break
        resume_transport()
        await asyncio.sleep(0)
    for _ in range(32):
        resume_transport()
        await asyncio.sleep(0)
    return await task


async def _await_sink[T](sink: NativeAsyncType[T] | server_native_async_type[T]) -> T | None:
    return await sink


async def complete_both[A, B](left: NativeAsyncType[A], right: server_native_async_type[B]) -> tuple[A | None, B | None]:
    left_task = asyncio.create_task(_await_sink(left))
    right_task = asyncio.create_task(_await_sink(right))
    for _ in range(10000):
        if left_task.done() and right_task.done():
            break
        resume_transport()
        await asyncio.sleep(0)
    for _ in range(32):
        resume_transport()
        await asyncio.sleep(0)
    return await left_task, await right_task


async def expect_error[T](sink: NativeAsyncType[T] | server_native_async_type[T], expect: ErrorType, msg: str) -> None:
    try:
        await complete(sink)
    except ResultError as err:
        check(err.error == expect, msg)
        return
    check(False, msg)


async def main() -> int:
    global client_conn, server_conn
    unbound = ClientOutbound()
    await expect_error(unbound.builtins.empty(), make_error_api_not_bound(), "api_not_bound")

    client_calls = ClientOutbound()
    client_in = ClientHandlers()
    client_conn = ClientConnector(client_write, client_calls, client_in, ClientCodec())

    server_calls = ServerOutbound()
    server_in = ServerHandlers()
    server_conn = ServerConnector(server_write, server_calls, server_in, ServerCodec())

    first = client_calls.builtins.empty()
    second = client_calls.builtins.get_u16()
    await expect_error(second, make_error_buffer_busy(), "buffer_busy")
    await complete(first)
    check(True, "empty")

    check(await complete(client_calls.builtins.get_u16()) == 42, "get_u16")

    await complete(client_calls.builtins.set_u16(77))
    check(server_in.builtins.last_u16 == 77, "set_u16")

    await complete(client_calls.builtins.set_u16_reply(55))
    check(server_in.builtins.last_u16 == 55, "set_u16_reply")

    check(await complete(client_calls.builtins.echo_u16(9)) == 9, "echo_u16")

    check(same_text(await complete(client_calls.builtins.get_string()), "hello"), "get_string")
    check(same_text(await complete(client_calls.builtins.echo_string("wire")), "wire"), "echo_string")

    struct_value = await complete(client_calls.user_defined.get_struct())
    check(struct_value is not None and same_text(struct_value.text, "tok") and struct_value.number == 99, "get_struct")

    echoed = await complete(client_calls.user_defined.echo_struct(ClientStruct("echo", 4)))
    check(echoed is not None and same_text(echoed.text, "echo") and echoed.number == 4, "echo_struct")

    alternative = await complete(client_calls.user_defined.get_alternative())
    check(alternative is not None and alternative_index(alternative) == 0 and isinstance(alternative_value(alternative, 0), ClientStruct), "get_alternative")

    echoed_alt = await complete(client_calls.user_defined.echo_alternative(make_alternative(1, "alt")))
    check(echoed_alt is not None and alternative_index(echoed_alt) == 1 and same_text(alternative_value(echoed_alt, 1), "alt"), "echo_alternative")

    got_list = await complete(client_calls.user_defined.get_list())
    check(got_list is not None and len(got_list) == 2 and list_texts(got_list) == ["a", "b"], "get_list")

    echoed_list = await complete(client_calls.user_defined.echo_list(["x", "y"]))
    check(echoed_list is not None and len(echoed_list) == 2 and list_texts(echoed_list) == ["x", "y"], "echo_list")

    got_bytes = await complete(client_calls.builtins.get_bytes())
    check(got_bytes is not None and got_bytes == b"\x01\x02\x03", "get_bytes")

    echoed_bytes = await complete(client_calls.builtins.echo_bytes(b"\x09\x08"))
    check(echoed_bytes is not None and echoed_bytes == b"\x09\x08", "echo_bytes")

    check(await complete(client_calls.user_defined.get_enum()) == EnumType.Alpha, "get_enum")
    check(await complete(client_calls.user_defined.echo_enum(EnumType.Beta)) == EnumType.Beta, "echo_enum")

    mapped = await complete(client_calls.user_defined.get_map())
    check(mapped is not None and mapped == {"k": 7}, "get_map")

    echoed_map = await complete(client_calls.user_defined.echo_map({"m": 4}))
    check(echoed_map is not None and echoed_map == {"m": 4}, "echo_map")

    got_set = await complete(client_calls.user_defined.get_set())
    check(got_set is not None and got_set == {"a", "b"}, "get_set")

    echoed_set = await complete(client_calls.user_defined.echo_set({"x", "y"}))
    check(echoed_set is not None and echoed_set == {"x", "y"}, "echo_set")

    structs = await complete(client_calls.user_defined.get_list_struct())
    check(structs is not None and len(structs) == 1 and same_text(structs[0].text, "t") and structs[0].number == 3, "get_list_struct")

    check(await complete(server_calls.builtins.get_u16()) == 7, "server get_u16")
    await complete(server_calls.builtins.empty())
    check(True, "server empty")

    client_u16, server_u16 = await complete_both(client_calls.builtins.get_u16(), server_calls.builtins.get_u16())
    check(client_u16 == 42 and server_u16 == 7, "concurrent get_u16")

    if fails:
        print(f"{fails} failures", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
