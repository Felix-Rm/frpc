from frpc.codegen.backends.cpp.ns import absolute_ns, cfg_sym, qualify_name
from frpc.codegen.backends.cpp.syms import cfg_cview, cfg_element, error_ok, qualified_cpp_type
from frpc.codegen.backends.python.idents import dispatch as py_dispatch
from frpc.codegen.backends.python.idents import ident, internal_send as py_internal_send
from frpc.codegen.backends.python.types import collect_py_names, py_type
from frpc.codegen.backends.typescript.idents import dispatch as ts_dispatch
from frpc.codegen.backends.typescript.idents import internal_send as ts_internal_send
from frpc.codegen.backends.typescript.types import collect_ts_names, ts_type
from frpc.codegen.names import Names
from frpc.config import CodeStyle, IdentStyle
from frpc.ir.model import RpcLeaf
from frpc.ir.typespec import ListType, MapType, NamedType, PrimitiveType, SetType, VoidType

from tests.conftest import CPP_STYLE, PYTHON_STYLE, SCRIPT_STYLE

PASCAL = CodeStyle(classes=IdentStyle.PASCAL, functions=IdentStyle.CAMEL, types=IdentStyle.PASCAL, members=IdentStyle.CAMEL, enums=IdentStyle.PASCAL)


def _leaf(fqn: str) -> RpcLeaf:
    return RpcLeaf(fqn.rsplit(".", 1)[-1], fqn, "client", "server", [], VoidType(), False, 1000)


def test_cpp_namespace_qualification():
    assert absolute_ns("frpc::config") == "::frpc::config"
    assert absolute_ns("") == ""
    assert qualify_name("frpc::types", "builtin_u16") == "::frpc::types::builtin_u16"
    assert cfg_sym("classes", "message_buffer_type::view_type", "frpc::config", CPP_STYLE) == "::frpc::config::message_buffer_type::view_type"
    assert cfg_sym("types", "u16_type", "myproj::cfg", PASCAL) == "::myproj::cfg::U16Type"


def test_cpp_config_helpers_and_types():
    assert cfg_cview("frpc::config", CPP_STYLE) == "::frpc::config::message_buffer_type::const_view_type"
    assert cfg_element("frpc::config", CPP_STYLE) == "::frpc::config::active_call_buffer_type::element_type"
    assert error_ok("frpc::config", CPP_STYLE) == "::frpc::config::make_error_ok()"
    nested = MapType(PrimitiveType("string"), ListType(NamedType("enum_type")))
    assert qualified_cpp_type(nested, "frpc::config", "frpc::types", CPP_STYLE) == "::frpc::config::map_type<::frpc::types::builtin_string, ::frpc::config::list_type<::frpc::types::enum_type>>"
    assert qualified_cpp_type(VoidType(), "frpc::config", "frpc::types", CPP_STYLE) == "void"
    assert qualified_cpp_type(SetType(PrimitiveType("string")), "frpc::config", "frpc::types", CPP_STYLE) == "::frpc::config::set_type<::frpc::types::builtin_string>"


def test_python_idents_and_types():
    names = Names(PYTHON_STYLE)
    leaf = _leaf("user_defined.echo_u16")
    assert ident(names, "class") == "class_"
    assert ident(names, "value") == "value"
    assert py_internal_send(names, leaf, "frpc") == "_frpc_internal_send_user_defined_echo_u16"
    assert py_dispatch(names, leaf) == "self.user_defined.echo_u16"
    assert py_type(names, ListType(PrimitiveType("u16"))) == "ListType[BuiltinU16]"
    assert py_type(names, SetType(PrimitiveType("string"))) == "SetType[BuiltinString]"
    builtins: set[str] = set()
    containers: set[str] = set()
    named: set[str] = set()
    collect_py_names(names, MapType(PrimitiveType("string"), NamedType("enum_type")), builtins, containers, named)
    assert builtins == {"BuiltinString"}
    assert containers == {"map_type"}
    assert named == {"EnumType"}


def test_typescript_idents_and_types():
    names = Names(SCRIPT_STYLE)
    leaf = _leaf("user_defined.echo_u16")
    assert ts_internal_send(names, leaf, "frpc") == "_frpcInternalSendUserDefinedEchoU16"
    assert ts_dispatch(names, leaf) == "this.userDefined.echoU16"
    assert ts_type(names, ListType(PrimitiveType("u16"))) == "ListType<BuiltinU16>"
    assert ts_type(names, SetType(PrimitiveType("string"))) == "SetType<BuiltinString>"
    builtins: set[str] = set()
    containers: set[str] = set()
    named: set[str] = set()
    collect_ts_names(names, MapType(PrimitiveType("string"), NamedType("enum_type")), builtins, containers, named)
    assert builtins == {"BuiltinString"}
    assert containers == {"map_type"}
    assert named == {"EnumType"}
