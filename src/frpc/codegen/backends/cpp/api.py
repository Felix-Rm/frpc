from frpc.codegen.backends.cpp.idents import (
    call_method_signature,
    emit_handler_virtual,
    func_name,
    glue_func,
    leaf_internal_receive,
    leaf_internal_reply,
    leaf_internal_send,
    member_name,
    method_args,
    method_params,
    nested_class_part,
    nested_qual,
    nested_type_ref,
    subinterface_member,
)
from frpc.codegen.backends.cpp.layout import (
    GENERATED_BANNER,
    append_access_section,
    extend_with_members,
    fn_def,
    qualify_type_ns,
    wrap_namespace,
)
from frpc.codegen.backends.cpp.protocol import (
    emit_call_internal_body,
    emit_inbound_flush,
    emit_inbound_on_package,
    emit_inbound_request_internal,
    emit_outbound_on_package,
    emit_outbound_response_internal,
)
from frpc.codegen.backends.cpp.ns import cfg_sym, qualify_name
from frpc.codegen.backends.cpp.syms import cfg_cview, cfg_element, error_type, qualified_cpp_type
from frpc.codegen.common import has_errors, write_text
from frpc.codegen.writer import Writer
from frpc.config import CodeStyle, CppEndpointConfig
from frpc.ir.model import Ir, NamespaceNode, RpcLeaf
from frpc.ir.typespec import VoidType
from frpc.ir.protocol import InboundProtocol, OutboundProtocol, build_inbound_protocol, build_outbound_protocol
from frpc.issue import Issue


def _emit_call_forward(
    leaf: RpcLeaf,
    *,
    qual: str,
    root_name: str,
    config_ns: str,
    type_ns: str,
    style: CodeStyle,
    name_prefix: str,
    impl_out: list[str],
) -> str:
    params = method_params(leaf, config_ns, type_ns, style)
    name = func_name(leaf.name, style)
    args = method_args(leaf, style)
    internal = leaf_internal_send(leaf, style, name_prefix)
    root_mem = member_name("root", style)
    to_native = cfg_sym("functions", "result_to_native_async", config_ns, style)
    impl_out.append(
        fn_def(
            f"decltype(auto) {qual}::{name}({params})",
            [f"return {to_native}({root_mem}.{internal}({args}));"],
        )
    )
    return f"decltype(auto) {name}({params});"


def _emit_nested_class(
    node: NamespaceNode,
    class_name: str,
    kind: str,
    *,
    root_name: str,
    parent_type: str | None,
    nest_path: list[str],
    codec_name: str,
    config_ns: str,
    type_ns: str,
    connector_ns: str,
    connector_classname: str,
    style: CodeStyle,
    name_prefix: str,
    cpp_out: list[str],
    impl_out: list[str],
    proto: OutboundProtocol | InboundProtocol,
) -> str:
    root_mem = member_name("root", style)
    connector_mem = member_name("connector", style)
    connector_ty = qualify_name(connector_ns, connector_classname)
    cspan = cfg_cview(config_ns, style)
    is_root = parent_type is None
    qual = nested_qual(root_name, nest_path, style) if nest_path else root_name

    nested_defs: list[str] = []
    for child_name in sorted(node.children):
        child = node.children[child_name]
        child_cls = nested_class_part(child_name, style)
        nested_defs.append(
            _emit_nested_class(
                child,
                child_cls,
                kind,
                root_name=root_name,
                parent_type=class_name,
                nest_path=[*nest_path, child_name],
                codec_name=codec_name,
                config_ns=config_ns,
                type_ns=type_ns,
                connector_ns=connector_ns,
                connector_classname=connector_classname,
                style=style,
                name_prefix=name_prefix,
                cpp_out=cpp_out,
                impl_out=impl_out,
                proto=proto,
            )
        )

    public_lines: list[str] = []
    private_lines: list[str] = []
    member_lines: list[str] = []

    for nested in nested_defs:
        public_lines.append(nested)
        public_lines.append("")

    if is_root:
        if kind == "handler":
            public_lines.append(f"virtual ~{class_name}() = default;")
        if kind == "call":
            ctor_inits: list[str] = []
            for child_name in sorted(node.children):
                mem = subinterface_member(child_name, style)
                ctor_inits.append(f"{mem}(*this)")
            if ctor_inits:
                public_lines.append(f"constexpr {class_name}();")
                impl_out.append(
                    fn_def(
                        f"constexpr {qual}::{class_name}()",
                        [],
                        ctor_init=", ".join(ctor_inits),
                    )
                )
            else:
                public_lines.append(f"constexpr {class_name}() = default;")
        else:
            public_lines.append(f"constexpr {class_name}() = default;")

        private_lines.append(f"friend class {connector_ty};")
        attach = glue_func("attach", style, name_prefix)
        private_lines.append(f"constexpr void {attach}({connector_ty}* c);")
        impl_out.append(
            fn_def(
                f"constexpr void {qual}::{attach}({connector_ty}* c)",
                [f"{connector_mem} = c;"],
            )
        )
        on_package = glue_func("on_package", style, name_prefix)
        err_ty = error_type(config_ns, style)
        private_lines.append(f"{err_ty} {on_package}({cspan}& buffer);")
        if kind == "call":
            assert isinstance(proto, OutboundProtocol)
            cpp_out.append(
                emit_outbound_on_package(
                    proto,
                    root_name=qual,
                    codec=codec_name,
                    config_ns=config_ns,
                    style=style,
                    name_prefix=name_prefix,
                )
            )
        else:
            assert isinstance(proto, InboundProtocol)
            cpp_out.append(
                emit_inbound_on_package(
                    proto,
                    root_name=qual,
                    codec=codec_name,
                    config_ns=config_ns,
                    style=style,
                    name_prefix=name_prefix,
                )
            )
    else:
        if kind == "handler":
            public_lines.append(f"constexpr virtual ~{class_name}() = default;")
        else:
            assert parent_type is not None
            private_lines.append(f"friend class {parent_type};")
            child_suffix = _call_child_init_suffix(node, style, root_expr="root")
            private_lines.append(f"constexpr explicit {class_name}({root_name}& root);")
            impl_out.append(
                fn_def(
                    f"constexpr {qual}::{class_name}({root_name}& root)",
                    [],
                    ctor_init=f"{root_mem}(root){child_suffix}".lstrip(", "),
                )
            )

    for child_name in sorted(node.children):
        child_cls = nested_class_part(child_name, style)
        child_ref = nested_type_ref(child_cls, style, name=child_name)
        getter = func_name(child_name, style)
        if kind == "handler":
            public_lines.append(f"virtual constexpr {child_ref}& {getter}() = 0;")
        else:
            mem = subinterface_member(child_name, style)
            public_lines.append(f"constexpr {child_ref}& {getter}();")
            impl_ret = nested_type_ref(f"{qual}::{child_cls}", style, name=child_name)
            impl_out.append(
                fn_def(
                    f"constexpr {impl_ret}& {qual}::{getter}()",
                    [f"return {mem};"],
                )
            )

    if kind == "handler":
        for leaf in node.leaves:
            public_lines.append(emit_handler_virtual(leaf, config_ns, type_ns, style))
    else:
        for leaf in node.leaves:
            if is_root:
                params = method_params(leaf, config_ns, type_ns, style)
                name = func_name(leaf.name, style)
                args = method_args(leaf, style)
                send = leaf_internal_send(leaf, style, name_prefix)
                to_native = cfg_sym("functions", "result_to_native_async", config_ns, style)
                public_lines.append(f"decltype(auto) {name}({params});")
                impl_out.append(
                    fn_def(
                        f"decltype(auto) {qual}::{name}({params})",
                        [f"return {to_native}({send}({args}));"],
                    )
                )
            else:
                public_lines.append(
                    _emit_call_forward(
                        leaf,
                        qual=qual,
                        root_name=root_name,
                        config_ns=config_ns,
                        type_ns=type_ns,
                        style=style,
                        name_prefix=name_prefix,
                        impl_out=impl_out,
                    )
                )

    if is_root:
        u16_t = cfg_sym("types", "u16_type", config_ns, style)
        slot_t = cfg_element(config_ns, style)
        if kind == "call":
            assert isinstance(proto, OutboundProtocol)
            for proc in proto.sends:
                leaf = proc.leaf
                _, ret = call_method_signature(leaf, config_ns, type_ns, style)
                params = method_params(leaf, config_ns, type_ns, style)
                send = leaf_internal_send(leaf, style, name_prefix)
                private_lines.append(f"{ret} {send}({params});")
                cpp_out.append(
                    emit_call_internal_body(
                        leaf,
                        root_name=root_name,
                        codec=codec_name,
                        config_ns=config_ns,
                        type_ns=type_ns,
                        style=style,
                        name_prefix=name_prefix,
                        call_id_width=proc.width,
                        call_id=proc.call_id,
                        timeout_ms=proc.timeout_ms,
                    )
                )
                if not leaf.oneway:
                    receive = leaf_internal_receive(leaf, style, name_prefix)
                    private_lines.append(f"{err_ty} {receive}({slot_t}& slot, {cspan}& buffer);")
                    cpp_out.append(
                        emit_outbound_response_internal(
                            leaf,
                            root_name=root_name,
                            codec=codec_name,
                            config_ns=config_ns,
                            type_ns=type_ns,
                            style=style,
                            name_prefix=name_prefix,
                        )
                    )
        else:
            assert isinstance(proto, InboundProtocol)
            for proc in proto.handles:
                leaf = proc.leaf
                receive = leaf_internal_receive(leaf, style, name_prefix)
                private_lines.append(f"{err_ty} {receive}({u16_t} correlation, {cspan}& buffer);")
                if not leaf.oneway:
                    reply = leaf_internal_reply(leaf, style, name_prefix)
                    if leaf.returns is None or isinstance(leaf.returns, VoidType):
                        private_lines.append(f"{cfg_sym('types', 'bool_type', config_ns, style)} {reply}({u16_t} correlation);")
                    else:
                        private_lines.append(f"{cfg_sym('types', 'bool_type', config_ns, style)} {reply}({u16_t} correlation, {qualified_cpp_type(leaf.returns, config_ns, type_ns, style)} const& reply);")
                cpp_out.append(
                    emit_inbound_request_internal(
                        leaf,
                        root_name=root_name,
                        codec=codec_name,
                        config_ns=config_ns,
                        type_ns=type_ns,
                        style=style,
                        name_prefix=name_prefix,
                        call_id_width=proc.width,
                        call_id=proc.call_id,
                    )
                )
            flush = glue_func("flush_replies", style, name_prefix)
            private_lines.append(f"void {flush}();")
            cpp_out.append(emit_inbound_flush(root_name=qual, style=style, name_prefix=name_prefix))
            member_lines.append(f"struct {member_name('handler_pending', style)} {{ virtual ~{member_name('handler_pending', style)}() = default; }};")
            member_lines.append(f"std::deque<std::unique_ptr<{member_name('handler_pending', style)}>> {member_name('pending_handlers', style)}{{}};")
            member_lines.append(f"std::deque<std::function<{cfg_sym('types', 'bool_type', config_ns, style)}()>> {member_name('queued_replies', style)}{{}};")
            member_lines.append(f"{cfg_sym('types', 'bool_type', config_ns, style)} {member_name('flushing_replies', style)} = false;")
        member_lines.append(f"{connector_ty}* {connector_mem} = nullptr;")
        if kind == "call":
            for child_name in sorted(node.children):
                child_cls = nested_class_part(child_name, style)
                child_ref = nested_type_ref(child_cls, style, name=child_name)
                mem = subinterface_member(child_name, style)
                member_lines.append(f"{child_ref} {mem};")
    else:
        if kind == "call":
            member_lines.append(f"{root_name}& {root_mem};")
            for child_name in sorted(node.children):
                child_cls = nested_class_part(child_name, style)
                child_ref = nested_type_ref(child_cls, style, name=child_name)
                mem = subinterface_member(child_name, style)
                member_lines.append(f"{child_ref} {mem};")

    extend_with_members(private_lines, member_lines)

    w = Writer.c_family()
    w.line(f"class {class_name} {{")
    append_access_section(w, " public:", public_lines)
    append_access_section(w, " private:", private_lines)
    w.line()
    w.line("};")
    if kind == "handler":
        w.line()
        w.include(_emit_handler_mixin(node, class_name, config_ns=config_ns, type_ns=type_ns, style=style))
    return w.text().rstrip("\n")


def _emit_handler_mixin(node: NamespaceNode, class_name: str, *, config_ns: str, type_ns: str, style: CodeStyle) -> str:
    to_result = cfg_sym("functions", "native_async_to_result", config_ns, style)
    sink = cfg_sym("classes", "result_sink_type", config_ns, style)
    children = sorted(node.children)
    w = Writer.c_family()
    w.line("template <typename Derived>")
    w.line(f"class {class_name}_native : public {class_name} {{")
    with w.indent():
        w.line("public:")
        with w.indent():
            inits = ["derived_(&derived)"]
            for child_name in children:
                getter = func_name(child_name, style)
                inits.append(f"{member_name(child_name, style)}_native_(derived.{getter}())")
            w.line(f"constexpr explicit {class_name}_native(Derived& derived) : {', '.join(inits)} {{}}")
            for child_name in children:
                child_cls = nested_class_part(child_name, style)
                child_ref = nested_type_ref(child_cls, style, name=child_name)
                getter = func_name(child_name, style)
                mem = f"{member_name(child_name, style)}_native_"
                w.line(f"constexpr {child_ref}& {getter}() override {{")
                with w.indent():
                    w.line(f"return {mem};")
                w.line("}")
            for leaf in node.leaves:
                params = method_params(leaf, config_ns, type_ns, style)
                args = method_args(leaf, style)
                name = func_name(leaf.name, style)
                if leaf.oneway or isinstance(leaf.returns, VoidType):
                    value = "void"
                else:
                    assert leaf.returns is not None
                    value = qualified_cpp_type(leaf.returns, config_ns, type_ns, style)
                w.line(f"{sink}<{value}> {name}({params}) override {{")
                with w.indent():
                    w.line(f"return {to_result}<{value}>(derived_->{name}({args}));")
                w.line("}")
        w.line()
        w.line("private:")
        with w.indent():
            w.line("Derived* derived_ = nullptr;")
            for child_name in children:
                child_cls = nested_class_part(child_name, style)
                getter = func_name(child_name, style)
                mem = f"{member_name(child_name, style)}_native_"
                nested = f"{class_name}::{child_cls}_native<std::remove_cvref_t<decltype(std::declval<Derived&>().{getter}())>>"
                w.line(f"{nested} {mem};")
    w.line("};")
    return w.text()


def _call_child_init_suffix(node: NamespaceNode, style: CodeStyle, *, root_expr: str) -> str:
    parts: list[str] = []
    for child_name in sorted(node.children):
        mem = subinterface_member(child_name, style)
        parts.append(f"{mem}({root_expr})")
    if not parts:
        return ""
    return ", " + ", ".join(parts)


def _emit_tree_classes(
    node: NamespaceNode,
    class_name: str,
    kind: str,
    *,
    root_name: str,
    codec_name: str,
    config_ns: str,
    type_ns: str,
    connector_ns: str,
    connector_classname: str,
    style: CodeStyle,
    name_prefix: str,
    proto: OutboundProtocol | InboundProtocol,
    cpp_out: list[str] | None = None,
    impl_out: list[str] | None = None,
) -> str:
    if cpp_out is None:
        cpp_out = []
    if impl_out is None:
        impl_out = []
    return _emit_nested_class(
        node,
        class_name,
        kind,
        root_name=root_name,
        parent_type=None,
        nest_path=[],
        codec_name=codec_name,
        config_ns=config_ns,
        type_ns=type_ns,
        connector_ns=connector_ns,
        connector_classname=connector_classname,
        style=style,
        name_prefix=name_prefix,
        cpp_out=cpp_out,
        impl_out=impl_out,
        proto=proto,
    )


def _emit_api_pair(
    ir: Ir,
    endpoint: CppEndpointConfig,
    *,
    kind: str,
    tree: NamespaceNode,
    entry: CppEndpointConfig.FileEntry,
) -> list[Issue]:
    assert entry.source_path is not None
    assert entry.impl_header_path is not None
    assert entry.impl_import_path is not None
    config_ns = endpoint.frpc_config.namespace
    types_ns = qualify_type_ns(endpoint.types.namespace)
    codec_ns = qualify_type_ns(endpoint.codec.namespace)
    connector_ns = endpoint.connector.namespace
    style = endpoint.code_style
    proto: OutboundProtocol | InboundProtocol = build_outbound_protocol(ir) if kind == "call" else build_inbound_protocol(ir)
    cpp_out: list[str] = []
    impl_out: list[str] = []
    body = _emit_tree_classes(
        tree,
        entry.classname,
        kind,
        root_name=entry.classname,
        codec_name=f"{codec_ns}::{endpoint.codec.classname}",
        config_ns=config_ns,
        type_ns=types_ns,
        connector_ns=connector_ns,
        connector_classname=endpoint.connector.classname,
        style=style,
        name_prefix=endpoint.name_prefix,
        proto=proto,
        cpp_out=cpp_out,
        impl_out=impl_out,
    )
    handler_includes = '#include <deque>\n#include <functional>\n#include <memory>\n#include <type_traits>\n#include <utility>\n' if kind == "handler" else ""
    header = f"""\
#pragma once
{GENERATED_BANNER}
{handler_includes}#include "{endpoint.types.import_path}"
#include "{endpoint.connector.import_path}"
#include "{endpoint.codec.import_path}"

{wrap_namespace(entry.namespace, body)}
#include "{entry.impl_import_path}"
"""
    issues = write_text(entry.header_path, header)
    if has_errors(issues):
        return issues
    impl_body = "\n\n".join(impl_out) + ("\n" if impl_out else "")
    impl = f"""\
#pragma once
{GENERATED_BANNER}
{wrap_namespace(entry.namespace, impl_body)}
"""
    issues.extend(write_text(entry.impl_header_path, impl))
    if has_errors(issues):
        return issues
    cpp_body = "\n\n".join(cpp_out) + ("\n" if cpp_out else "")
    cpp = f"""\
{GENERATED_BANNER}
#include "{entry.import_path}"

{wrap_namespace(entry.namespace, cpp_body)}
"""
    issues.extend(write_text(entry.source_path, cpp))
    return issues


def emit_outbound_api(ir: Ir, endpoint: CppEndpointConfig) -> list[Issue]:
    return _emit_api_pair(
        ir,
        endpoint,
        kind="call",
        tree=ir.call_tree.root,
        entry=endpoint.outbound_api,
    )


def emit_inbound_api(ir: Ir, endpoint: CppEndpointConfig) -> list[Issue]:
    return _emit_api_pair(
        ir,
        endpoint,
        kind="handler",
        tree=ir.handler_tree.root,
        entry=endpoint.inbound_api,
    )
