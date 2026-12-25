import asyncio
import sys

from .client_codec import Codec as ClientCodec
from .client_types import Alternative, EnumType, StructType as ClientStruct
from .client_config import AlternativeType, BytesType, ErrorType, ListType, MapType, ResultError, StringType, make_error_api_not_bound, make_error_buffer_busy, make_result, MessageBufferType, ResultSinkType, ResultSourceType
from .client_connector import Connector as ClientConnector
from .client_handlers import ClientHandlers
from .client_outbound_api import OutboundApi as ClientOutbound
from .server_codec import Codec as ServerCodec
from .server_config import make_result as make_server_result
from .server_config import MessageBufferType as server_message_buffer_type
from .server_config import ResultSinkType as server_result_sink_type
from .server_config import ResultSourceType as server_result_source_type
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


def same_text(value: StringType | None, text: str) -> bool:
    raw = text.encode("utf-8")
    return value is not None and len(value) == len(raw) and bytes(value.data()) == raw


def list_texts(value: ListType[StringType]) -> list[bytes]:
    return [bytes(item.data()) for item in value]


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


def client_write(span: MessageBufferType.ConstViewType) -> ResultSinkType[int]:
    parts = make_result()
    server_inbox.extend(bytes(span.data()))
    client_write_wait.pending = True
    client_write_wait.size = len(span)
    client_write_wait.source = parts.source
    return parts.sink


def server_write(span: server_message_buffer_type.ConstViewType) -> server_result_sink_type[int]:
    parts = make_server_result()
    client_inbox.extend(bytes(span.data()))
    server_write_wait.pending = True
    server_write_wait.size = len(span)
    server_write_wait.source = parts.source
    return parts.sink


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


async def complete[T](sink: ResultSinkType[T] | server_result_sink_type[T]) -> T | None:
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


async def _await_sink[T](sink: ResultSinkType[T] | server_result_sink_type[T]) -> T | None:
    return await sink


async def expect_error(sink: ResultSinkType[object] | server_result_sink_type[object], expect: ErrorType, msg: str) -> None:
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
    check(same_text(await complete(client_calls.builtins.echo_string(StringType("wire"))), "wire"), "echo_string")

    struct_value = await complete(client_calls.user_defined.get_struct())
    check(struct_value is not None and same_text(struct_value.text, "tok") and struct_value.number == 99, "get_struct")

    echoed = await complete(client_calls.user_defined.echo_struct(ClientStruct(StringType("echo"), 4)))
    check(echoed is not None and same_text(echoed.text, "echo") and echoed.number == 4, "echo_struct")

    alternative = await complete(client_calls.user_defined.get_alternative())
    check(alternative is not None and alternative.index() == 0 and isinstance(alternative.value(0), ClientStruct), "get_alternative")

    echoed_alt = await complete(client_calls.user_defined.echo_alternative(AlternativeType(1, StringType("alt"))))
    check(echoed_alt is not None and echoed_alt.index() == 1 and same_text(echoed_alt.value(1), "alt"), "echo_alternative")

    got_list = await complete(client_calls.user_defined.get_list())
    check(got_list is not None and len(got_list) == 2 and list_texts(got_list) == [b"a", b"b"], "get_list")

    echoed_list = await complete(client_calls.user_defined.echo_list(ListType([StringType("x"), StringType("y")])))
    check(echoed_list is not None and len(echoed_list) == 2 and list_texts(echoed_list) == [b"x", b"y"], "echo_list")

    got_bytes = await complete(client_calls.builtins.get_bytes())
    check(got_bytes is not None and bytes(got_bytes.data()) == b"\x01\x02\x03", "get_bytes")

    echoed_bytes = await complete(client_calls.builtins.echo_bytes(BytesType(b"\x09\x08")))
    check(echoed_bytes is not None and bytes(echoed_bytes.data()) == b"\x09\x08", "echo_bytes")

    check(await complete(client_calls.user_defined.get_enum()) == EnumType.Alpha, "get_enum")
    check(await complete(client_calls.user_defined.echo_enum(EnumType.Beta)) == EnumType.Beta, "echo_enum")

    mapped = await complete(client_calls.user_defined.get_map())
    check(mapped is not None and len(mapped) == 1 and same_text(mapped.begin().key(), "k") and mapped.begin().value() == 7, "get_map")

    echo_map = MapType()
    echo_map.insert(StringType("m"), 4)
    echoed_map = await complete(client_calls.user_defined.echo_map(echo_map))
    check(echoed_map is not None and len(echoed_map) == 1 and same_text(echoed_map.begin().key(), "m") and echoed_map.begin().value() == 4, "echo_map")

    structs = await complete(client_calls.user_defined.get_list_struct())
    check(structs is not None and len(structs) == 1 and same_text(structs.begin().value().text, "t") and structs.begin().value().number == 3, "get_list_struct")

    check(await complete(server_calls.builtins.get_u16()) == 7, "server get_u16")
    await complete(server_calls.builtins.empty())
    check(True, "server empty")

    if fails:
        print(f"{fails} failures", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
