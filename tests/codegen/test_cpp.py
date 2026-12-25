from dataclasses import replace
from pathlib import Path

from frpc.codegen.backends.cpp.emit import Emitter
from frpc.config import CodeStyle, IdentStyle
from frpc.ir.model import Ir

from tests.conftest import cpp_endpoint, emit_checked, peer_ir


def test_cpp_emitter_writes_public_surface(demo_ir: Ir, tmp_path: Path):
    emit_checked(Emitter(), cpp_endpoint(tmp_path), demo_ir)
    outbound = (tmp_path / "outbound_api.hpp").read_text(encoding="utf-8")
    inbound = (tmp_path / "inbound_api.hpp").read_text(encoding="utf-8")
    codec = (tmp_path / "codec.hpp").read_text(encoding="utf-8")
    types = (tmp_path / "types.hpp").read_text(encoding="utf-8")
    assert "class outbound_api" in outbound
    assert "set_u16(" in outbound
    assert "frpc_internal_send_builtins_empty(" in outbound
    assert "virtual ::frpc::config::result_sink_type<void> set_u16(" in inbound
    assert "static constexpr void encode_frpc_u16(" in codec
    assert "check_decode_frpc_u16(" not in codec
    assert "using builtin_u16 = ::frpc::config::u16_type;" in types
    assert (tmp_path / "connector.hpp").is_file()
    assert (tmp_path / "config.hpp").is_file()
    assert not (tmp_path / "codec.cpp").exists()


def test_cpp_config_connector_nested_namespace(demo_ir: Ir, tmp_path: Path):
    style = CodeStyle(classes=IdentStyle.PASCAL, functions=IdentStyle.CAMEL, types=IdentStyle.PASCAL, members=IdentStyle.CAMEL, enums=IdentStyle.PASCAL)
    endpoint = cpp_endpoint(tmp_path, style=style, namespace_root="myproj", connector_classname="Transport", connector_namespace="myproj::net", config_namespace="myproj::cfg")
    emit_checked(Emitter(), endpoint, demo_ir)
    assert "namespace myproj::cfg {" in (tmp_path / "config.hpp").read_text(encoding="utf-8")
    assert "using BuiltinU16 = ::myproj::cfg::U16Type;" in (tmp_path / "types.hpp").read_text(encoding="utf-8")
    connector = (tmp_path / "connector.hpp").read_text(encoding="utf-8")
    assert "namespace myproj::net {" in connector
    assert "class Transport" in connector
    outbound = (tmp_path / "outbound_api.hpp").read_text(encoding="utf-8")
    assert "namespace myproj::outbound {" in outbound
    assert "::myproj::net::Transport*" in outbound


def test_cpp_name_prefix_renames_glue(demo_ir: Ir, tmp_path: Path):
    emit_checked(Emitter(), cpp_endpoint(tmp_path, name_prefix="rpc"), demo_ir)
    outbound = (tmp_path / "outbound_api.hpp").read_text(encoding="utf-8")
    connector = (tmp_path / "connector.ipp").read_text(encoding="utf-8")
    assert "rpc_internal_send_builtins_empty" in outbound
    assert "frpc_internal_send_builtins_empty" not in outbound
    assert "rpc_attach(" in connector
    assert "frpc_attach" not in connector


def test_cpp_user_defined_files_are_kept(tmp_path: Path):
    endpoint = cpp_endpoint(tmp_path)
    endpoint = replace(
        endpoint,
        codec=replace(endpoint.codec, user_defined=True),
        frpc_config=replace(endpoint.frpc_config, user_defined=True),
    )
    assert endpoint.codec.impl_header_path is not None
    assert endpoint.frpc_config.impl_header_path is not None
    endpoint.codec.header_path.write_text("// user codec\n", encoding="utf-8")
    endpoint.codec.impl_header_path.write_text("// user codec impl\n", encoding="utf-8")
    endpoint.frpc_config.header_path.write_text("// user config\n", encoding="utf-8")
    endpoint.frpc_config.impl_header_path.write_text("// user config impl\n", encoding="utf-8")
    emit_checked(Emitter(), endpoint, peer_ir())
    assert endpoint.codec.header_path.read_text(encoding="utf-8") == "// user codec\n"
    assert endpoint.codec.impl_header_path.read_text(encoding="utf-8") == "// user codec impl\n"
    assert endpoint.frpc_config.header_path.read_text(encoding="utf-8") == "// user config\n"
    assert endpoint.frpc_config.impl_header_path.read_text(encoding="utf-8") == "// user config impl\n"
    assert endpoint.outbound_api.header_path.is_file()
    assert endpoint.types.header_path.is_file()
