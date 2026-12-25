from pathlib import Path

from frpc.codegen.backends.typescript.emit import Emitter
from frpc.ir.model import Ir

from tests.conftest import emit_checked, typescript_endpoint


def test_typescript_emitter_writes_public_surface(demo_ir: Ir, tmp_path: Path):
    emit_checked(Emitter(), typescript_endpoint(tmp_path), demo_ir)
    outbound = (tmp_path / "outbound-api.ts").read_text(encoding="utf-8")
    inbound = (tmp_path / "inbound-api.ts").read_text(encoding="utf-8")
    codec = (tmp_path / "codec.ts").read_text(encoding="utf-8")
    types = (tmp_path / "types.ts").read_text(encoding="utf-8")
    assert "export class OutboundApi" in outbound
    assert "setU16(" in outbound
    assert "_frpcInternalSendBuiltinsEmpty" in outbound
    assert "from './types.js'" in outbound
    assert "export abstract class InboundApi" in inbound
    assert "export class Codec" in codec
    assert "static check_decode_frpc_u16(" in codec
    assert "export class StructType" in types
    assert "export type BuiltinU16 = U16Type;" in types
    assert (tmp_path / "connector.ts").is_file()
    assert (tmp_path / "config.ts").is_file()
    connector = (tmp_path / "connector.ts").read_text(encoding="utf-8")
    assert "(candidate & 0xfffe) | 0" in connector
    assert "(correlation & 1) !== 0" in connector
    assert "Parameters<typeof empty>" in inbound


def test_typescript_name_prefix_renames_glue(demo_ir: Ir, tmp_path: Path):
    emit_checked(Emitter(), typescript_endpoint(tmp_path, name_prefix="rpc"), demo_ir)
    outbound = (tmp_path / "outbound-api.ts").read_text(encoding="utf-8")
    connector = (tmp_path / "connector.ts").read_text(encoding="utf-8")
    assert "_rpcInternalSendBuiltinsEmpty" in outbound
    assert "_frpcInternalSendBuiltinsEmpty" not in outbound
    assert "rpcAttach(" in connector
    assert "frpcAttach" not in connector
