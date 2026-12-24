from frpc.codegen.backends.cpp.ns import cfg_sym
from frpc.codegen.backends.cpp.syms import qualified_cpp_type
from frpc.codegen.codestyle import format_ident
from frpc.codegen.names import Names
from frpc.config import CodeStyle
from frpc.ir.leaves import leaf_path
from frpc.ir.model import RpcLeaf
from frpc.ir.typespec import VoidType


def member_name(name: str, style: CodeStyle) -> str:
    return format_ident(name, style.members)


def subinterface_member(name: str, style: CodeStyle) -> str:
    return format_ident(f"{name}_subinterface", style.members)


def func_name(name: str, style: CodeStyle) -> str:
    return format_ident(name, style.functions)


def _internal_func(name: str, style: CodeStyle, prefix: str) -> str:
    return format_ident(f"{prefix}_internal_{name}", style.functions)


def glue_func(name: str, style: CodeStyle, prefix: str) -> str:
    return Names(style).connector_fn(name, prefix)


def _class_part(name: str, style: CodeStyle) -> str:
    return format_ident(name, style.classes)


def nested_class_part(name: str, style: CodeStyle) -> str:
    return _class_part(name, style)


def nested_type_ref(class_name: str, style: CodeStyle, *, name: str) -> str:
    if _class_part(name, style) == func_name(name, style):
        return f"class {class_name}"
    return class_name


def method_params(leaf: RpcLeaf, config_ns: str, type_ns: str, style: CodeStyle) -> str:
    return ", ".join(f"{qualified_cpp_type(t, config_ns, type_ns, style)} const& {func_name(n, style)}" for n, t in leaf.args)


def method_args(leaf: RpcLeaf, style: CodeStyle) -> str:
    return ", ".join(func_name(n, style) for n, _ in leaf.args)


def call_method_signature(leaf: RpcLeaf, config_ns: str, type_ns: str, style: CodeStyle) -> tuple[str, str]:
    params = method_params(leaf, config_ns, type_ns, style)
    name = func_name(leaf.name, style)
    result = cfg_sym("classes", "result_sink_type", config_ns, style)
    if leaf.oneway or isinstance(leaf.returns, VoidType):
        ret = f"{result}<void>"
    else:
        assert leaf.returns is not None
        ret = f"{result}<{qualified_cpp_type(leaf.returns, config_ns, type_ns, style)}>"
    return f"{ret} {name}({params})", ret


def leaf_internal_send(leaf: RpcLeaf, style: CodeStyle, prefix: str) -> str:
    return _internal_func(f"send_{leaf_path(leaf)}", style, prefix)


def leaf_internal_receive(leaf: RpcLeaf, style: CodeStyle, prefix: str) -> str:
    return _internal_func(f"receive_{leaf_path(leaf)}", style, prefix)


def getter_chain(path: list[str], style: CodeStyle) -> str:
    return ".".join(f"{func_name(seg, style)}()" for seg in path)


def nested_qual(root_name: str, path: list[str], style: CodeStyle) -> str:
    parts = [root_name, *(nested_class_part(seg, style) for seg in path)]
    return "::".join(parts)


def _handler_return_type(leaf: RpcLeaf, config_ns: str, type_ns: str, style: CodeStyle) -> str:
    if leaf.oneway or isinstance(leaf.returns, VoidType):
        return "void"
    assert leaf.returns is not None
    return qualified_cpp_type(leaf.returns, config_ns, type_ns, style)


def emit_handler_virtual(leaf: RpcLeaf, config_ns: str, type_ns: str, style: CodeStyle) -> str:
    params = method_params(leaf, config_ns, type_ns, style)
    ret = _handler_return_type(leaf, config_ns, type_ns, style)
    return f"virtual constexpr {ret} {func_name(leaf.name, style)}({params}) = 0;"
