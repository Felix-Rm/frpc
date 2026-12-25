from frpc.codegen.codestyle import format_ident
from frpc.codegen.backends.cpp.ns import cfg_sym, qualify_name
from frpc.config import CodeStyle
from frpc.ir.typespec import ListType, MapType, NamedType, PrimitiveType, SetType, TypeExpr, VoidType


def type_name(name: str, style: CodeStyle) -> str:
    return format_ident(name, style.types)


def field_name(name: str, style: CodeStyle) -> str:
    return format_ident(name, style.functions)


def enum_variant(name: str, style: CodeStyle) -> str:
    return format_ident(name, style.enums)


def error_type(config_ns: str, style: CodeStyle) -> str:
    return cfg_sym("classes", "error_type", config_ns, style)


def cfg_view(config_ns: str, style: CodeStyle) -> str:
    return cfg_sym("classes", "message_buffer_type::view_type", config_ns, style)


def cfg_cview(config_ns: str, style: CodeStyle) -> str:
    return cfg_sym("classes", "message_buffer_type::const_view_type", config_ns, style)


def cfg_element(config_ns: str, style: CodeStyle) -> str:
    return cfg_sym("classes", "active_call_buffer_type::element_type", config_ns, style)


def make_error(name: str, config_ns: str, style: CodeStyle) -> str:
    return f"{cfg_sym('functions', f'make_error_{name}', config_ns, style)}()"


def error_ok(config_ns: str, style: CodeStyle) -> str:
    return make_error("ok", config_ns, style)


def error_invalid_enum(config_ns: str, style: CodeStyle) -> str:
    return make_error("invalid_enum", config_ns, style)


def error_invalid_variant(config_ns: str, style: CodeStyle) -> str:
    return make_error("invalid_variant", config_ns, style)


def error_incomplete(config_ns: str, style: CodeStyle) -> str:
    return make_error("incomplete", config_ns, style)


def fail_unless_ok(call: str, ok: str) -> str:
    return f"if (auto err = {call}; err != {ok}) return err;"


def builtin_alias_name(prim: str, style: CodeStyle) -> str:
    return format_ident(f"builtin_{prim}", style.types)


def local_cpp_type(expr: TypeExpr, config_ns: str, style: CodeStyle) -> str:
    match expr:
        case VoidType():
            return "void"
        case PrimitiveType(name=n):
            return builtin_alias_name(n, style)
        case NamedType(name=n):
            return type_name(n, style)
        case ListType(element=e):
            return f"{cfg_sym('types', 'list_type', config_ns, style)}<{local_cpp_type(e, config_ns, style)}>"
        case MapType(key=k, value=v):
            return f"{cfg_sym('types', 'map_type', config_ns, style)}<{local_cpp_type(k, config_ns, style)}, {local_cpp_type(v, config_ns, style)}>"
        case SetType(element=e):
            return f"{cfg_sym('types', 'set_type', config_ns, style)}<{local_cpp_type(e, config_ns, style)}>"
        case _:
            return "/* unknown */"


def qualified_cpp_type(expr: TypeExpr, config_ns: str, types_ns: str, style: CodeStyle) -> str:
    match expr:
        case VoidType():
            return "void"
        case PrimitiveType(name=n):
            return qualify_name(types_ns, builtin_alias_name(n, style))
        case NamedType(name=n):
            return qualify_name(types_ns, type_name(n, style))
        case ListType(element=e):
            return f"{cfg_sym('types', 'list_type', config_ns, style)}<{qualified_cpp_type(e, config_ns, types_ns, style)}>"
        case MapType(key=k, value=v):
            return f"{cfg_sym('types', 'map_type', config_ns, style)}<{qualified_cpp_type(k, config_ns, types_ns, style)}, {qualified_cpp_type(v, config_ns, types_ns, style)}>"
        case SetType(element=e):
            return f"{cfg_sym('types', 'set_type', config_ns, style)}<{qualified_cpp_type(e, config_ns, types_ns, style)}>"
        case _:
            return "/* unknown */"
