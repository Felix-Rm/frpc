from dataclasses import replace
from pathlib import Path

from frpc.codegen.backends.python.emit import Emitter
from frpc.codegen.backends.python.imports import relative_python_import
from frpc.ir.model import Ir

from tests.conftest import emit_checked, peer_ir, python_endpoint


def test_python_emitter_writes_public_surface(demo_ir: Ir, tmp_path: Path):
    emit_checked(Emitter(), python_endpoint(tmp_path), demo_ir)
    outbound = (tmp_path / "outbound_api.py").read_text(encoding="utf-8")
    inbound = (tmp_path / "inbound_api.py").read_text(encoding="utf-8")
    codec = (tmp_path / "codec.py").read_text(encoding="utf-8")
    types = (tmp_path / "types.py").read_text(encoding="utf-8")
    assert "class OutboundApi" in outbound
    assert "def set_u16" in outbound
    assert "_frpc_internal_send_builtins_empty" in outbound
    assert "from .types import" in outbound
    assert "from .codec import" in outbound
    assert "class InboundApi" in inbound
    assert "class Codec" in codec
    assert "class StructType" in types
    assert "type BuiltinU16 = U16Type" in types
    assert (tmp_path / "connector.py").is_file()
    assert (tmp_path / "config.py").is_file()
    connector = (tmp_path / "connector.py").read_text(encoding="utf-8")
    assert "(candidate & 0xFFFE) | 0" in connector
    assert "(correlation & 1) != 0" in connector


def test_relative_python_import_crosses_parents():
    assert relative_python_import(Path("/proj/generated/client/outbound_api.py"), Path("/proj/generated/client/types.py")) == ".types"
    assert relative_python_import(Path("/proj/generated/client/outbound_api.py"), Path("/proj/generated/config.py")) == "..config"
    assert relative_python_import(Path("/proj/a/b/api.py"), Path("/proj/c/d/types.py")) == "...c.d.types"


def test_python_name_prefix_renames_glue(demo_ir: Ir, tmp_path: Path):
    emit_checked(Emitter(), python_endpoint(tmp_path, name_prefix="rpc"), demo_ir)
    outbound = (tmp_path / "outbound_api.py").read_text(encoding="utf-8")
    connector = (tmp_path / "connector.py").read_text(encoding="utf-8")
    assert "_rpc_internal_send_builtins_empty" in outbound
    assert "_frpc_internal_send_builtins_empty" not in outbound
    assert "rpc_attach" in connector
    assert "frpc_attach" not in connector


def test_python_user_defined_files_are_kept(tmp_path: Path):
    endpoint = python_endpoint(tmp_path)
    endpoint = replace(
        endpoint,
        codec=replace(endpoint.codec, user_defined=True),
        frpc_config=replace(endpoint.frpc_config, user_defined=True),
    )
    endpoint.codec.path.write_text("# user codec\n", encoding="utf-8")
    endpoint.frpc_config.path.write_text("# user config\n", encoding="utf-8")
    emit_checked(Emitter(), endpoint, peer_ir())
    assert endpoint.codec.path.read_text(encoding="utf-8") == "# user codec\n"
    assert endpoint.frpc_config.path.read_text(encoding="utf-8") == "# user config\n"
    assert endpoint.outbound_api.path.is_file()
    assert endpoint.types.path.is_file()
