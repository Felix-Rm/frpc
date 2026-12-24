import sys

from .client_codec import Codec as ClientCodec
from .client_types import Alternative, EnumType, StructType as ClientStruct
from .client_config import AlternativeType, BytesType, ErrorType, ListType, MapType, StringType, make_error_api_not_bound, make_error_buffer_busy, make_result, MessageBufferType, ResultSinkType, ResultSourceType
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


def drive(done: list[bool]) -> bool:
    for _ in range(10000):
        if done[0]:
            break
        resume_transport()
    for _ in range(32):
        resume_transport()
    return done[0]


def main() -> int:
    global client_conn, server_conn
    unbound = ClientOutbound()
    unbound_err = {"v": False}

    def on_unbound(err: ErrorType) -> None:
        unbound_err["v"] = err == make_error_api_not_bound()

    unbound.builtins.empty().on_error(on_unbound)
    check(unbound_err["v"], "api_not_bound")

    client_calls = ClientOutbound()
    client_in = ClientHandlers()
    client_conn = ClientConnector(client_write, client_calls, client_in, ClientCodec())

    server_calls = ServerOutbound()
    server_in = ServerHandlers()
    server_conn = ServerConnector(server_write, server_calls, server_in, ServerCodec())

    first = client_calls.builtins.empty()
    second = client_calls.builtins.get_u16()
    busy = {"v": False}

    def on_busy(err: ErrorType) -> None:
        busy["v"] = err == make_error_buffer_busy()

    second.on_error(on_busy)
    check(busy["v"], "buffer_busy")
    done = [False]

    def on_empty() -> None:
        done[0] = True

    first.on_result(on_empty)
    first.on_error(lambda err: print(f"empty error {err}", file=sys.stderr))
    check(drive(done), "empty drive")
    check(done[0], "empty")

    got: dict[str, int | None] = {"v": None}
    done = [False]

    def on_u16(value: int) -> None:
        got["v"] = value
        done[0] = value == 42

    result = client_calls.builtins.get_u16()
    result.on_result(on_u16)
    check(drive(done), "get_u16 drive")
    check(got["v"] == 42, "get_u16")

    done = [False]
    result = client_calls.builtins.set_u16(77)
    result.on_result(lambda: done.__setitem__(0, True))
    check(drive(done), "set_u16 drive")
    check(done[0] and server_in.builtins.last_u16 == 77, "set_u16")

    done = [False]
    result = client_calls.builtins.set_u16_reply(55)
    result.on_result(lambda: done.__setitem__(0, True))
    check(drive(done), "set_u16_reply drive")
    check(done[0] and server_in.builtins.last_u16 == 55, "set_u16_reply")

    got_echo: dict[str, int | None] = {"v": None}
    done = [False]

    def on_echo(value: int) -> None:
        got_echo["v"] = value
        done[0] = value == 9

    result = client_calls.builtins.echo_u16(9)
    result.on_result(on_echo)
    check(drive(done), "echo_u16 drive")
    check(got_echo["v"] == 9, "echo_u16")

    got_s: dict[str, StringType | None] = {"v": None}
    done = [False]

    def on_string(value: StringType) -> None:
        got_s["v"] = value
        done[0] = same_text(value, "hello")

    result = client_calls.builtins.get_string()
    result.on_result(on_string)
    check(drive(done), "get_string drive")
    check(same_text(got_s["v"], "hello"), "get_string")

    got_echo_s: dict[str, StringType | None] = {"v": None}
    done = [False]

    def on_echo_string(value: StringType) -> None:
        got_echo_s["v"] = value
        done[0] = same_text(value, "wire")

    result = client_calls.builtins.echo_string(StringType("wire"))
    result.on_result(on_echo_string)
    check(drive(done), "echo_string drive")
    check(same_text(got_echo_s["v"], "wire"), "echo_string")

    got_t: dict[str, ClientStruct | None] = {"v": None}
    done = [False]

    def on_struct(value: ClientStruct) -> None:
        got_t["v"] = value
        done[0] = value is not None and same_text(value.text, "tok") and value.number == 99

    result = client_calls.user_defined.get_struct()
    result.on_result(on_struct)
    check(drive(done), "get_struct drive")
    struct_value = got_t["v"]
    check(struct_value is not None and same_text(struct_value.text, "tok") and struct_value.number == 99, "get_struct")

    got_echo_struct: dict[str, ClientStruct | None] = {"v": None}
    done = [False]

    def on_echo_struct(value: ClientStruct) -> None:
        got_echo_struct["v"] = value
        done[0] = value is not None and same_text(value.text, "echo") and value.number == 4

    result = client_calls.user_defined.echo_struct(ClientStruct(StringType("echo"), 4))
    result.on_result(on_echo_struct)
    check(drive(done), "echo_struct drive")
    echoed = got_echo_struct["v"]
    check(echoed is not None and same_text(echoed.text, "echo") and echoed.number == 4, "echo_struct")

    got_l: dict[str, Alternative | None] = {"v": None}
    done = [False]

    def on_alternative(value: Alternative) -> None:
        got_l["v"] = value
        done[0] = value is not None and value.index() == 0 and isinstance(value.value(0), ClientStruct)

    result = client_calls.user_defined.get_alternative()
    result.on_result(on_alternative)
    check(drive(done), "get_alternative drive")
    alternative = got_l["v"]
    check(alternative is not None and alternative.index() == 0 and isinstance(alternative.value(0), ClientStruct), "get_alternative")

    got_echo_alt: dict[str, Alternative | None] = {"v": None}
    done = [False]

    def on_echo_alternative(value: Alternative) -> None:
        got_echo_alt["v"] = value
        done[0] = value is not None and value.index() == 1 and same_text(value.value(1), "alt")

    result = client_calls.user_defined.echo_alternative(AlternativeType(1, StringType("alt")))
    result.on_result(on_echo_alternative)
    check(drive(done), "echo_alternative drive")
    echoed_alt = got_echo_alt["v"]
    check(echoed_alt is not None and echoed_alt.index() == 1 and same_text(echoed_alt.value(1), "alt"), "echo_alternative")

    got_list: dict[str, ListType[StringType] | None] = {"v": None}
    done = [False]

    def on_list(value: ListType[StringType]) -> None:
        got_list["v"] = value
        done[0] = value is not None and len(value) == 2 and list_texts(value) == [b"a", b"b"]

    result = client_calls.user_defined.get_list()
    result.on_result(on_list)
    check(drive(done), "get_list drive")
    check(got_list["v"] is not None and len(got_list["v"]) == 2 and list_texts(got_list["v"]) == [b"a", b"b"], "get_list")

    got_echo_list: dict[str, ListType[StringType] | None] = {"v": None}
    done = [False]

    def on_echo_list(value: ListType[StringType]) -> None:
        got_echo_list["v"] = value
        done[0] = value is not None and len(value) == 2 and list_texts(value) == [b"x", b"y"]

    result = client_calls.user_defined.echo_list(ListType([StringType("x"), StringType("y")]))
    result.on_result(on_echo_list)
    check(drive(done), "echo_list drive")
    check(got_echo_list["v"] is not None and len(got_echo_list["v"]) == 2 and list_texts(got_echo_list["v"]) == [b"x", b"y"], "echo_list")

    got_bytes: dict[str, BytesType | None] = {"v": None}
    done = [False]

    def on_bytes(value: BytesType) -> None:
        got_bytes["v"] = value
        done[0] = bytes(value.data()) == b"\x01\x02\x03"

    result = client_calls.builtins.get_bytes()
    result.on_result(on_bytes)
    check(drive(done), "get_bytes drive")
    check(got_bytes["v"] is not None and bytes(got_bytes["v"].data()) == b"\x01\x02\x03", "get_bytes")

    got_echo_bytes: dict[str, BytesType | None] = {"v": None}
    done = [False]

    def on_echo_bytes(value: BytesType) -> None:
        got_echo_bytes["v"] = value
        done[0] = bytes(value.data()) == b"\x09\x08"

    result = client_calls.builtins.echo_bytes(BytesType(b"\x09\x08"))
    result.on_result(on_echo_bytes)
    check(drive(done), "echo_bytes drive")
    check(got_echo_bytes["v"] is not None and bytes(got_echo_bytes["v"].data()) == b"\x09\x08", "echo_bytes")

    got_enum: dict[str, EnumType | None] = {"v": None}
    done = [False]

    def on_enum(value: EnumType) -> None:
        got_enum["v"] = value
        done[0] = value == EnumType.Alpha

    result = client_calls.user_defined.get_enum()
    result.on_result(on_enum)
    check(drive(done), "get_enum drive")
    check(got_enum["v"] == EnumType.Alpha, "get_enum")

    got_echo_enum: dict[str, EnumType | None] = {"v": None}
    done = [False]

    def on_echo_enum(value: EnumType) -> None:
        got_echo_enum["v"] = value
        done[0] = value == EnumType.Beta

    result = client_calls.user_defined.echo_enum(EnumType.Beta)
    result.on_result(on_echo_enum)
    check(drive(done), "echo_enum drive")
    check(got_echo_enum["v"] == EnumType.Beta, "echo_enum")

    got_map: dict[str, MapType[StringType, int] | None] = {"v": None}
    done = [False]

    def on_map(value: MapType[StringType, int]) -> None:
        got_map["v"] = value
        if value is None or len(value) != 1:
            done[0] = False
            return
        entry = value.begin()
        done[0] = same_text(entry.key(), "k") and entry.value() == 7

    result = client_calls.user_defined.get_map()
    result.on_result(on_map)
    check(drive(done), "get_map drive")
    mapped = got_map["v"]
    check(mapped is not None and len(mapped) == 1 and same_text(mapped.begin().key(), "k") and mapped.begin().value() == 7, "get_map")

    echo_map = MapType()
    echo_map.insert(StringType("m"), 4)
    got_echo_map: dict[str, MapType[StringType, int] | None] = {"v": None}
    done = [False]

    def on_echo_map(value: MapType[StringType, int]) -> None:
        got_echo_map["v"] = value
        if value is None or len(value) != 1:
            done[0] = False
            return
        entry = value.begin()
        done[0] = same_text(entry.key(), "m") and entry.value() == 4

    result = client_calls.user_defined.echo_map(echo_map)
    result.on_result(on_echo_map)
    check(drive(done), "echo_map drive")
    echoed_map = got_echo_map["v"]
    check(echoed_map is not None and len(echoed_map) == 1 and same_text(echoed_map.begin().key(), "m") and echoed_map.begin().value() == 4, "echo_map")

    got_structs: dict[str, ListType[ClientStruct] | None] = {"v": None}
    done = [False]

    def on_structs(value: ListType[ClientStruct]) -> None:
        got_structs["v"] = value
        if value is None or len(value) != 1:
            done[0] = False
            return
        item = value.begin().value()
        done[0] = same_text(item.text, "t") and item.number == 3

    result = client_calls.user_defined.get_list_struct()
    result.on_result(on_structs)
    check(drive(done), "get_list_struct drive")
    structs = got_structs["v"]
    check(structs is not None and len(structs) == 1 and same_text(structs.begin().value().text, "t") and structs.begin().value().number == 3, "get_list_struct")

    got_rev: dict[str, int | None] = {"v": None}
    done = [False]

    def on_rev(value: int) -> None:
        got_rev["v"] = value
        done[0] = value == 7

    result = server_calls.builtins.get_u16()
    result.on_result(on_rev)
    check(drive(done), "server get_u16 drive")
    check(got_rev["v"] == 7, "server get_u16")

    done = [False]
    result = server_calls.builtins.empty()
    result.on_result(lambda: done.__setitem__(0, True))
    check(drive(done), "server empty drive")
    check(done[0], "server empty")

    if fails:
        print(f"{fails} failures", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
