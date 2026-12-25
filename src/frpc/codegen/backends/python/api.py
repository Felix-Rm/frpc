from pathlib import Path

from frpc.codegen.backends.python.idents import ident, internal_send
from frpc.codegen.backends.python.protocol import emit_inbound_runtime, emit_outbound_runtime
from frpc.codegen.backends.python.types import collect_py_names, py_type
from frpc.ir.leaves import iter_leaves
from frpc.codegen.names import Names
from frpc.codegen.writer import Writer
from frpc.config import CodeStyle
from frpc.ir.model import Ir, NamespaceNode, RpcLeaf
from frpc.ir.typespec import VoidType
from frpc.issue import Issue


def _api_type_imports(names: Names, ir: Ir, leaves: list[RpcLeaf]) -> tuple[list[str], list[str]]:
    builtins: set[str] = set()
    containers: set[str] = set()
    named: set[str] = set()
    for leaf in leaves:
        for _, arg_type in leaf.args:
            collect_py_names(names, arg_type, builtins, containers, named)
        if leaf.returns is not None:
            collect_py_names(names, leaf.returns, builtins, containers, named)
    type_names = [names.named_type(name) for name in ir.schema.type_order if names.named_type(name) in named]
    type_names.extend(sorted(builtins))
    return (type_names, sorted(containers))


def _emit_handler_methods(names: Names, leaf: RpcLeaf, w: Writer) -> None:
    params = ", ".join((f"{ident(names, n)}: {py_type(names, t)}" for n, t in leaf.args))
    arglist = f", {params}" if params else ""
    if leaf.oneway or isinstance(leaf.returns, VoidType):
        value = "None"
    else:
        value = py_type(names, leaf.returns)
    ret = f"{names.config_class('native_async_type')}[{value}] | {names.config_class('result_sink_type')}[{value}] | Awaitable[{value}]"
    w.line("@abstractmethod")
    w.line(f"def {names.field(leaf.name)}(self{arglist}) -> {ret}:")
    with w.indent():
        w.line("...")
    w.line()


def _emit_call_methods(names: Names, leaf: RpcLeaf, w: Writer, *, nested: bool, name_prefix: str) -> None:
    params = ", ".join((f"{ident(names, n)}: {py_type(names, t)}" for n, t in leaf.args))
    arglist = f", {params}" if params else ""
    args = ", ".join((ident(names, n) for n, _ in leaf.args))
    if leaf.oneway or isinstance(leaf.returns, VoidType):
        ret = f"{names.config_class('native_async_type')}[None]"
    else:
        ret = f"{names.config_class('native_async_type')}[{py_type(names, leaf.returns)}]"
    send = internal_send(names, leaf, name_prefix)
    target = f"self._root.{send}" if nested else f"self.{send}"
    w.line(f"def {names.field(leaf.name)}(self{arglist}) -> {ret}:")
    with w.indent():
        w.line(f"return {names.config_fn('result_to_native_async')}({target}({args}))")
    w.line()


def _emit_class(names: Names, node: NamespaceNode, class_name: str, kind: str, parent_name: str | None, w: Writer, root_name: str, name_prefix: str, qual: str, runtime: str | None = None) -> None:
    is_root = parent_name is None
    base = "(ABC)" if kind == "handler" else ""
    w.line(f"class {class_name}{base}:")
    with w.indent():
        wrote = False
        for child_name in sorted(node.children):
            child = node.children[child_name]
            _emit_class(names, child, names.class_name(child_name), kind, class_name, w, root_name, name_prefix, f"{qual}.{names.class_name(child_name)}")
            wrote = True
        if kind == "handler":
            if is_root:
                w.line("def __init__(self) -> None:")
                with w.indent():
                    w.line("self._connector: Connector | None = None")
                    w.line("self._pending_sinks: list[object] = []")
                    w.line("self._queued_replies: list[Callable[[], bool]] = []")
                    w.line("self._flushing = False")
            else:
                w.line("def __init__(self) -> None:")
                with w.indent():
                    w.line("pass")
            w.line()
            wrote = True
            if is_root:
                for child_name in sorted(node.children):
                    w.line("@property")
                    w.line("@abstractmethod")
                    w.line(f"def {names.field(child_name)}(self) -> {names.class_name(child_name)}:")
                    with w.indent():
                        w.line("...")
                    w.line()
            for leaf in node.leaves:
                _emit_handler_methods(names, leaf, w)
                wrote = True
        else:
            if is_root:
                w.line("def __init__(self) -> None:")
                with w.indent():
                    w.line("self._connector: Connector | None = None")
                    for child_name in sorted(node.children):
                        w.line(f"self._{child_name} = {qual}.{names.class_name(child_name)}(self)")
            else:
                w.line(f"def __init__(self, root: {root_name}) -> None:")
                with w.indent():
                    w.line("self._root = root")
                    for child_name in sorted(node.children):
                        w.line(f"self._{child_name} = {qual}.{names.class_name(child_name)}(root)")
            w.line()
            wrote = True
            for child_name in sorted(node.children):
                w.line("@property")
                w.line(f"def {names.field(child_name)}(self) -> {names.class_name(child_name)}:")
                with w.indent():
                    w.line(f"return self._{child_name}")
                w.line()
            for leaf in node.leaves:
                _emit_call_methods(names, leaf, w, nested=not is_root, name_prefix=name_prefix)
                wrote = True
        if runtime:
            w.include(runtime)
            wrote = True
        if not wrote:
            w.line("pass")
            w.line()
    if kind == "handler":
        _emit_handler_mixin(names, node, class_name, w)


def _emit_handler_mixin(names: Names, node: NamespaceNode, class_name: str, w: Writer) -> None:
    mixin = f"{class_name}Native"
    w.line(f"class {mixin}({class_name}):")
    with w.indent():
        w.line("def __init_subclass__(cls, **kwargs: object) -> None:")
        with w.indent():
            w.line("super().__init_subclass__(**kwargs)")
            if node.leaves:
                w.line(f"for name in {tuple(names.field(leaf.name) for leaf in node.leaves)!r}:")
                with w.indent():
                    w.line("fn = cls.__dict__.get(name)")
                    w.line("if fn is None:")
                    with w.indent():
                        w.line("continue")
                    w.line("def wrapped(self: object, *args: object, _fn: Callable[..., object] = fn) -> object:")
                    with w.indent():
                        w.line(f"return {names.config_fn('native_async_to_result')}(_fn(self, *args))")
                    w.line("setattr(cls, name, wrapped)")
            else:
                w.line("return")
    w.line()


def _emit_tree_classes(names: Names, node: NamespaceNode, class_name: str, kind: str, parent_name: str | None, w: Writer, root_name: str | None = None, name_prefix: str = "frpc", runtime: str | None = None) -> None:
    root = class_name if root_name is None else root_name
    _emit_class(names, node, class_name, kind, parent_name, w, root, name_prefix, class_name, runtime=runtime if parent_name is None else None)


def emit_outbound_api(ir: Ir, target: Path, *, classname: str, codec_import: str, codec_classname: str, types_import: str, config_import: str, connector_import: str, name_prefix: str, style: CodeStyle) -> list[Issue]:
    names = Names(style)
    type_names, containers = _api_type_imports(names, ir, iter_leaves(ir.call_tree.root))
    type_import = f"from {codec_import} import {codec_classname}"
    if type_names:
        type_import += f"\nfrom {types_import} import {', '.join(type_names)}"
    config_names = [
        f"{names.config_class('active_call_buffer_type')}",
        f"{names.config_class('error_type')}",
        *[names.config_type(name) for name in containers],
        f"{names.config_class('message_buffer_type')}",
        f"{names.config_class('native_async_type')}",
        f"{names.config_class('result_parts')}",
        f"{names.config_class('result_sink_type')}",
        f"{names.config_fn('result_to_native_async')}",
        f"{names.config_fn('make_error_api_not_bound')}",
        f"{names.config_fn('make_error_buffer_busy')}",
        f"{names.config_fn('make_error_invalid_call_id')}",
        f"{names.config_fn('make_error_no_pending_message_slot')}",
        f"{names.config_fn('make_error_ok')}",
        f"{names.config_fn('make_result')}",
    ]
    w = Writer.python()
    w.line("# DO NOT EDIT - frpc generated file")
    w.line()
    w.line(f"from {config_import} import {', '.join(config_names)}")
    w.line(f"from {connector_import} import Connector")
    w.include(type_import)
    w.line()
    runtime = emit_outbound_runtime(names, ir, codec_classname, name_prefix)
    _emit_tree_classes(names, ir.call_tree.root, classname, "call", None, w, name_prefix=name_prefix, runtime=runtime)
    return w.write_to(target)


def emit_inbound_api(ir: Ir, target: Path, *, classname: str, codec_import: str, codec_classname: str, types_import: str, config_import: str, connector_import: str, name_prefix: str, style: CodeStyle) -> list[Issue]:
    names = Names(style)
    type_names, containers = _api_type_imports(names, ir, iter_leaves(ir.handler_tree.root))
    type_import = f"from {codec_import} import {codec_classname}"
    if type_names:
        type_import += f"\nfrom {types_import} import {', '.join(type_names)}"
    config_names = [
        f"{names.config_class('error_type')}",
        *[names.config_type(name) for name in containers],
        f"{names.config_class('message_buffer_type')}",
        f"{names.config_class('native_async_type')}",
        f"{names.config_class('result_sink_type')}",
        f"{names.config_fn('native_async_to_result')}",
        f"{names.config_fn('make_error_api_not_bound')}",
        f"{names.config_fn('make_error_buffer_busy')}",
        f"{names.config_fn('make_error_invalid_call_id')}",
        f"{names.config_fn('make_error_ok')}",
    ]
    w = Writer.python()
    w.line("# DO NOT EDIT - frpc generated file")
    w.line()
    w.line("from abc import ABC, abstractmethod")
    w.line("from collections.abc import Awaitable, Callable")
    w.line()
    w.line(f"from {config_import} import {', '.join(config_names)}")
    w.line(f"from {connector_import} import Connector")
    w.include(type_import)
    w.line()
    runtime = emit_inbound_runtime(names, ir, codec_classname, name_prefix)
    _emit_tree_classes(names, ir.handler_tree.root, classname, "handler", None, w, name_prefix=name_prefix, runtime=runtime)
    return w.write_to(target)
