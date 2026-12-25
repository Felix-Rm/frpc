from collections.abc import Callable
from pathlib import Path

from frpc.codegen.backends.typescript.idents import internal_send
from frpc.codegen.backends.typescript.protocol import emit_inbound_runtime, emit_outbound_runtime
from frpc.codegen.backends.typescript.types import collect_ts_names, ts_type
from frpc.codegen.common import write_text
from frpc.ir.leaves import iter_leaves
from frpc.codegen.names import Names
from frpc.codegen.writer import Writer
from frpc.config import CodeStyle
from frpc.ir.model import Ir, NamespaceNode, RpcLeaf
from frpc.ir.typespec import VoidType
from frpc.issue import Issue


def _emit_handler_methods(names: Names, leaf: RpcLeaf, w: Writer) -> None:
    params = ", ".join((f"{names.field(n)}: {ts_type(names, t)}" for n, t in leaf.args))
    if leaf.oneway or isinstance(leaf.returns, VoidType):
        value = "void"
    else:
        value = ts_type(names, leaf.returns)
    ret = f"{names.config_class('native_async_type')}<{value}> | {names.config_class('result_sink_type')}<{value}> | PromiseLike<{value}>"
    w.line(f"abstract {names.field(leaf.name)}({params}): {ret};")
    w.line()


def _emit_call_methods(names: Names, leaf: RpcLeaf, w: Writer, *, nested: bool, name_prefix: str) -> None:
    params = ", ".join((f"{names.field(n)}: {ts_type(names, t)}" for n, t in leaf.args))
    args = ", ".join((names.field(n) for n, _ in leaf.args))
    if leaf.oneway or isinstance(leaf.returns, VoidType):
        ret = f"{names.config_class('native_async_type')}<void>"
    else:
        ret = f"{names.config_class('native_async_type')}<{ts_type(names, leaf.returns)}>"
    send = internal_send(names, leaf, name_prefix)
    target = "this._root" if nested else "this"
    with w.block(f"{names.field(leaf.name)}({params}): {ret} {{", "}"):
        w.line(f"return {names.config_fn('result_to_native_async')}({target}.{send}({args}));")
    w.line()


def _emit_handler_mixin(names: Names, node: NamespaceNode, class_name: str, w: Writer) -> None:
    mixin = f"{class_name}Native"
    w.line(f"export abstract class {mixin} extends {class_name} {{")
    with w.indent():
        with w.block("constructor() {", "}"):
            w.line("super();")
            for leaf in node.leaves:
                name = names.field(leaf.name)
                w.line(f"const {name} = this.{name}.bind(this);")
                w.line(f"this.{name} = ((...args: Parameters<typeof {name}>) => {names.config_fn('native_async_to_result')}({name}(...args))) as typeof this.{name};")
    w.line("}")
    w.line()


def _child_type(names: Names, qual: str, child_name: str) -> str:
    return f"{qual}.{names.class_name(child_name)}"


def _emit_class(names: Names, node: NamespaceNode, class_name: str, kind: str, parent_name: str | None, w: Writer, name_prefix: str, qual: str, runtime: Callable[[Writer], None] | None = None, root_name: str | None = None) -> None:
    root = class_name if root_name is None else root_name
    is_root = parent_name is None
    abstract = "abstract " if kind == "handler" else ""
    w.line(f"export {abstract}class {class_name} {{")
    with w.indent():
        if kind == "handler":
            if is_root:
                w.line("protected _connector: Connector | null = null;")
                w.line("protected _pending_sinks: unknown[] = [];")
                w.line("protected _queued_replies: (() => boolean)[] = [];")
                w.line("protected _flushing = false;")
                w.line("constructor() {}")
                w.line()
                for child_name in sorted(node.children):
                    w.line(f"abstract readonly {names.field(child_name)}: {_child_type(names, qual, child_name)};")
                if node.children:
                    w.line()
            for leaf in node.leaves:
                _emit_handler_methods(names, leaf, w)
        else:
            if is_root:
                w.line("_connector: Connector | null = null;")
                for child_name in sorted(node.children):
                    w.line(f"readonly {names.field(child_name)}: {_child_type(names, qual, child_name)};")
                with w.block("constructor() {", "}"):
                    for child_name in sorted(node.children):
                        w.line(f"this.{names.field(child_name)} = new {_child_type(names, qual, child_name)}(this);")
                w.line()
            else:
                with w.block(f"constructor(private _root: {root}) {{", "}"):
                    for child_name in sorted(node.children):
                        w.line(f"this.{names.field(child_name)} = new {_child_type(names, qual, child_name)}(_root);")
                w.line()
                for child_name in sorted(node.children):
                    w.line(f"readonly {names.field(child_name)}: {_child_type(names, qual, child_name)};")
                if node.children:
                    w.line()
            for leaf in node.leaves:
                _emit_call_methods(names, leaf, w, nested=not is_root, name_prefix=name_prefix)
        if runtime is not None:
            runtime(w)
    w.line("}")
    w.line()
    if kind == "handler":
        _emit_handler_mixin(names, node, class_name, w)
    if node.children:
        w.line(f"export namespace {class_name} {{")
        with w.indent():
            for child_name in sorted(node.children):
                child = node.children[child_name]
                _emit_class(names, child, names.class_name(child_name), kind, class_name, w, name_prefix, _child_type(names, qual, child_name), root_name=root)
        w.line("}")
        w.line()


def _emit_tree_classes(names: Names, node: NamespaceNode, class_name: str, kind: str, parent_name: str | None, w: Writer, name_prefix: str, runtime: Callable[[Writer], None] | None = None) -> None:
    _emit_class(names, node, class_name, kind, parent_name, w, name_prefix, class_name, runtime=runtime if parent_name is None else None, root_name=class_name)


def _api_type_imports(names: Names, ir: Ir, leaves: list[RpcLeaf]) -> tuple[list[str], list[str]]:
    builtins: set[str] = set()
    containers: set[str] = set()
    named: set[str] = set()
    for leaf in leaves:
        for _, arg_type in leaf.args:
            collect_ts_names(names, arg_type, builtins, containers, named)
        if leaf.returns is not None:
            collect_ts_names(names, leaf.returns, builtins, containers, named)
    type_names = [names.named_type(name) for name in ir.schema.type_order if names.named_type(name) in named]
    type_names.extend(sorted(builtins))
    return (type_names, sorted(containers))


def _type_import(names: Names, codec_import: str, codec_classname: str, types_import: str, type_names: list[str]) -> str:
    lines = [f"import {{ {codec_classname} }} from '{codec_import}';"]
    if type_names:
        lines.append(f"import {{ {', '.join(type_names)} }} from '{types_import}';")
    return "\n".join(lines)


def render_outbound_api(ir: Ir, *, classname: str, connector_import: str, codec_import: str, codec_classname: str, types_import: str, config_import: str, name_prefix: str, style: CodeStyle) -> str:
    names = Names(style)
    w = Writer.c_family()
    w.line("// DO NOT EDIT - frpc generated file")
    w.line()
    type_names, containers = _api_type_imports(names, ir, iter_leaves(ir.call_tree.root))
    config_names = [
        f"{names.config_class('active_call_buffer_type')}",
        f"{names.config_class('error_type')}",
        *[names.config_type(name) for name in containers],
        f"{names.config_class('message_buffer_type')}",
        f"{names.config_class('native_async_type')}",
        f"{names.config_class('result_sink_type')}",
        f"{names.config_fn('result_to_native_async')}",
        f"{names.config_fn('make_error_api_not_bound')}",
        f"{names.config_fn('make_error_buffer_busy')}",
        f"{names.config_fn('make_error_invalid_call_id')}",
        f"{names.config_fn('make_error_no_pending_message_slot')}",
        f"{names.config_fn('make_error_ok')}",
        f"{names.config_fn('make_result')}",
    ]
    w.line(f"import {{ Connector }} from '{connector_import}';")
    w.line(f"import {{ {', '.join(config_names)} }} from '{config_import}';")
    w.include(_type_import(names, codec_import, codec_classname, types_import, type_names))
    w.line()
    w.line("function assert(condition: unknown): asserts condition {")
    w.line("  if (!condition) throw new Error();")
    w.line("}")
    w.line()
    _emit_tree_classes(names, ir.call_tree.root, classname, "call", None, w, name_prefix, runtime=lambda writer: emit_outbound_runtime(names, ir, codec_classname, name_prefix, writer))
    return w.text()


def render_inbound_api(ir: Ir, *, classname: str, connector_import: str, codec_import: str, codec_classname: str, types_import: str, config_import: str, name_prefix: str, style: CodeStyle) -> str:
    names = Names(style)
    w = Writer.c_family()
    w.line("// DO NOT EDIT - frpc generated file")
    w.line()
    type_names, containers = _api_type_imports(names, ir, iter_leaves(ir.handler_tree.root))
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
    w.line(f"import {{ Connector }} from '{connector_import}';")
    w.line(f"import {{ {', '.join(config_names)} }} from '{config_import}';")
    w.include(_type_import(names, codec_import, codec_classname, types_import, type_names))
    w.line()
    w.line("function assert(condition: unknown): asserts condition {")
    w.line("  if (!condition) throw new Error();")
    w.line("}")
    w.line()
    _emit_tree_classes(names, ir.handler_tree.root, classname, "handler", None, w, name_prefix, runtime=lambda writer: emit_inbound_runtime(names, ir, codec_classname, name_prefix, writer))
    return w.text()


def emit_outbound_api(ir: Ir, target: Path, *, classname: str, connector_import: str, codec_import: str, codec_classname: str, types_import: str, config_import: str, name_prefix: str, style: CodeStyle) -> list[Issue]:
    return write_text(target, render_outbound_api(ir, classname=classname, connector_import=connector_import, codec_import=codec_import, codec_classname=codec_classname, types_import=types_import, config_import=config_import, name_prefix=name_prefix, style=style))


def emit_inbound_api(ir: Ir, target: Path, *, classname: str, connector_import: str, codec_import: str, codec_classname: str, types_import: str, config_import: str, name_prefix: str, style: CodeStyle) -> list[Issue]:
    return write_text(target, render_inbound_api(ir, classname=classname, connector_import=connector_import, codec_import=codec_import, codec_classname=codec_classname, types_import=types_import, config_import=config_import, name_prefix=name_prefix, style=style))
