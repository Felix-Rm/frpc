import subprocess
import sys
from pathlib import Path

from frpc.codegen.backends.python.emit import Emitter

from tests.conftest import copy_runtime, emit_checked, peer_ir, python_endpoint


def _emit_peer(out: Path, prefix: str, self_participant: str, remote_participant: str) -> None:
    emit_checked(Emitter(), python_endpoint(out, self_participant=self_participant, remote_participant=remote_participant, file_prefix=f"{prefix}_", module_prefix=""), peer_ir(self_participant, remote_participant))


def test_generated_python_loopback(tmp_path: Path):
    package = tmp_path / "pyrt"
    package.mkdir()
    copy_runtime("py", package)
    _emit_peer(package, "client", "client", "server")
    _emit_peer(package, "server", "server", "client")
    run = subprocess.run([sys.executable, "-m", "pyrt.loopback"], check=False, capture_output=True, text=True, cwd=tmp_path)
    assert run.returncode == 0, run.stdout + run.stderr


def test_python_buffer_slice_survives_clear_and_immediate_write(tmp_path: Path):
    package = tmp_path / "pyrt"
    package.mkdir()
    copy_runtime("py", package)
    _emit_peer(package, "client", "client", "server")
    _emit_peer(package, "server", "server", "client")
    script = tmp_path / "immediate_write.py"
    script.write_text(
        """
import asyncio
import sys
from pyrt.client_config import MessageBufferType, make_result, result_to_native_async
from pyrt.server_config import MessageBufferType as ServerBuf, make_result as make_server_result, result_to_native_async as server_result_to_native_async
from pyrt.client_outbound_api import OutboundApi as ClientOutbound
from pyrt.server_outbound_api import OutboundApi as ServerOutbound
from pyrt.client_handlers import ClientHandlers
from pyrt.server_handlers import ServerHandlers
from pyrt.client_connector import Connector as ClientConnector
from pyrt.server_connector import Connector as ServerConnector
from pyrt.client_codec import Codec as ClientCodec
from pyrt.server_codec import Codec as ServerCodec

buf = MessageBufferType()
buf.resize(4)
held = buf.const_view(0, 4).data()
buf.clear()
assert bytes(held) == b"\\x00\\x00\\x00\\x00"
assert buf.size() == 0

client_inbox = bytearray()
server_inbox = bytearray()
client_conn = None
server_conn = None

def push(conn, inbox, Buf):
    if conn is None or not inbox:
        return
    incoming = Buf()
    incoming.resize(len(inbox))
    view = incoming.view(0, len(inbox))
    for i, byte in enumerate(inbox):
        view[i] = byte
    n = conn.receive_data(incoming.const_view(0, len(incoming)))
    if n:
        del inbox[:n]

def client_write(span):
    parts = make_result()
    server_inbox.extend(bytes(span.data()))
    parts.source.set_value(len(span))
    return result_to_native_async(parts.sink)

def server_write(span):
    parts = make_server_result()
    client_inbox.extend(bytes(span.data()))
    parts.source.set_value(len(span))
    return server_result_to_native_async(parts.sink)

async def pump():
    for _ in range(64):
        push(client_conn, client_inbox, MessageBufferType)
        push(server_conn, server_inbox, ServerBuf)
        await asyncio.sleep(0)

async def finish(awaitable):
    task = asyncio.create_task(await_value(awaitable))
    await pump()
    return await task

async def await_value(awaitable):
    return await awaitable

async def main():
    global client_conn, server_conn
    client_calls = ClientOutbound()
    server_calls = ServerOutbound()
    client_conn = ClientConnector(client_write, client_calls, ClientHandlers(), ClientCodec())
    server_conn = ServerConnector(server_write, server_calls, ServerHandlers(), ServerCodec())
    await finish(client_calls.builtins.empty())
    client_u16 = asyncio.create_task(await_value(client_calls.builtins.get_u16()))
    server_u16 = asyncio.create_task(await_value(server_calls.builtins.get_u16()))
    await pump()
    assert await client_u16 == 42
    assert await server_u16 == 7

asyncio.run(main())
""",
        encoding="utf-8",
    )
    run = subprocess.run([sys.executable, str(script)], check=False, capture_output=True, text=True, cwd=tmp_path)
    assert run.returncode == 0, run.stdout + run.stderr
