from pathlib import Path

from frpc.codegen.backends.javascript.emit import Emitter
from frpc.ir.model import Ir

from tests.conftest import emit_checked, javascript_endpoint


def test_javascript_emitter_writes_public_surface(demo_ir: Ir, tmp_path: Path):
    emit_checked(Emitter(), javascript_endpoint(tmp_path), demo_ir)
    outbound = (tmp_path / "outbound-api.js").read_text(encoding="utf-8")
    inbound = (tmp_path / "inbound-api.js").read_text(encoding="utf-8")
    codec = (tmp_path / "codec.js").read_text(encoding="utf-8")
    types = (tmp_path / "types.js").read_text(encoding="utf-8")
    assert "export class OutboundApi" in outbound
    assert "setU16(" in outbound
    assert "_frpcInternalSendBuiltinsEmpty" in outbound
    assert "export class InboundApi" in inbound
    assert "export class Codec" in codec
    assert "class StructType" in types
    assert ": BuiltinU16" not in outbound
    assert (tmp_path / "connector.js").is_file()
    assert (tmp_path / "config.js").is_file()


def test_javascript_name_prefix_renames_glue(demo_ir: Ir, tmp_path: Path):
    emit_checked(Emitter(), javascript_endpoint(tmp_path, name_prefix="rpc"), demo_ir)
    outbound = (tmp_path / "outbound-api.js").read_text(encoding="utf-8")
    connector = (tmp_path / "connector.js").read_text(encoding="utf-8")
    assert "_rpcInternalSendBuiltinsEmpty" in outbound
    assert "_frpcInternalSendBuiltinsEmpty" not in outbound
    assert "rpcAttach(" in connector
    assert "frpcAttach" not in connector
