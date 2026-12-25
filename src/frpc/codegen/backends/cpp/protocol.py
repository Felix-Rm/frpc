from frpc.codegen.backends.cpp.codec import check_encode_expr, decode_expr, encode_expr
from frpc.codegen.backends.cpp.idents import (
    call_method_signature,
    func_name,
    getter_chain,
    glue_func,
    leaf_internal_receive,
    leaf_internal_reply,
    leaf_internal_send,
    member_name,
    method_args,
    method_params,
)
from frpc.codegen.backends.cpp.ns import cfg_sym
from frpc.codegen.backends.cpp.syms import cfg_cview, cfg_element, error_ok, error_type, make_error, qualified_cpp_type
from frpc.codegen.names import Names
from frpc.codegen.writer import Writer
from frpc.config import CodeStyle
from frpc.ir.hashutil import format_enum_tag
from frpc.ir.model import RpcLeaf
from frpc.ir.protocol import InboundProtocol, OutboundProtocol
from frpc.ir.typespec import PrimitiveType, VoidType


def emit_call_internal_body(
    leaf: RpcLeaf,
    *,
    root_name: str,
    codec: str,
    config_ns: str,
    type_ns: str,
    style: CodeStyle,
    name_prefix: str,
    call_id_width: int,
    call_id: int,
    timeout_ms: int,
) -> str:
    _, ret = call_method_signature(leaf, config_ns, type_ns, style)
    method = leaf_internal_send(leaf, style, name_prefix)
    params = method_params(leaf, config_ns, type_ns, style)
    connector_mem = member_name("connector", style)
    err_not_bound = make_error("api_not_bound", config_ns, style)
    err_busy = make_error("buffer_busy", config_ns, style)
    ok = error_ok(config_ns, style)
    names = Names(style)
    prepare = names.connector_fn("prepare_message_buffer")
    flush = names.connector_fn("flush_message_buffer")
    create_corr = names.connector_fn("create_correlation")
    complete_err = names.connector_fn("set_error")
    u16_t = cfg_sym("types", "u16_type", config_ns, style)
    size_t = cfg_sym("types", "size_type", config_ns, style)
    call_id_ty = f"u{call_id_width}"
    call_id_lit = format_enum_tag(call_id, call_id_width)
    move_fn = cfg_sym("functions", "move", config_ns, style)
    conn = connector_mem

    timeout_expr = str(timeout_ms)

    w = Writer.c_family()
    with w.block(f"{ret} {root_name}::{method}({params}) {{", "}"):
        w.line(f"auto parts = {cfg_sym('functions', 'make_result', config_ns, style)}<{('void' if leaf.oneway or isinstance(leaf.returns, VoidType) else qualified_cpp_type(leaf.returns, config_ns, type_ns, style))}>();")
        with w.block(f"if ({conn} == nullptr) {{", "}"):
            w.line(f"parts.source.{complete_err}({err_not_bound});")
            w.line(f"return {move_fn}(parts.sink);")
        w.line(f"auto* prepared = {conn}->{prepare}();")
        with w.block("if (prepared == nullptr) {", "}"):
            w.line(f"parts.source.{complete_err}({err_busy});")
            w.line(f"return {move_fn}(parts.sink);")
        w.line("auto& message_buffer = *prepared;")
        w.line()

        def fail_check(call: str) -> None:
            with w.block(f"if (auto err = {call}; err != {ok}) {{", "}"):
                w.line(f"parts.source.{complete_err}(err);")
                w.line(f"return {move_fn}(parts.sink);")

        if leaf.oneway:
            w.line(f"{u16_t} correlation = 0;")
        else:
            w.line(f"auto correlation = {conn}->{create_corr}();")
        w.line()

        w.line("auto body_probe = message_buffer.view(message_buffer.size(), 0);")
        fail_check(check_encode_expr(PrimitiveType("u16"), "message_buffer", "body_probe", "correlation", codec, name_prefix))
        fail_check(check_encode_expr(PrimitiveType(call_id_ty), "message_buffer", "body_probe", call_id_lit, codec, name_prefix))
        for n, t in leaf.args:
            arg = func_name(n, style)
            fail_check(check_encode_expr(t, "message_buffer", "body_probe", arg, codec, name_prefix))
        w.line()
        w.line(f"{size_t} const body_len = message_buffer.size();")
        w.line("auto size_probe = message_buffer.view(message_buffer.size(), 0);")
        fail_check(check_encode_expr(PrimitiveType("size"), "message_buffer", "size_probe", "body_len", codec, name_prefix))
        w.line()
        w.line("auto buffer = message_buffer.view(0, message_buffer.size());")
        w.line(f"{encode_expr(PrimitiveType('size'), 'buffer', 'body_len', codec, name_prefix)};")
        w.line(f"{encode_expr(PrimitiveType('u16'), 'buffer', 'correlation', codec, name_prefix)};")
        w.line(f"{encode_expr(PrimitiveType(call_id_ty), 'buffer', call_id_lit, codec, name_prefix)};")
        for n, t in leaf.args:
            arg = func_name(n, style)
            w.line(f"{encode_expr(t, 'buffer', arg, codec, name_prefix)};")
        w.line()

        pending_timeout = "0" if leaf.oneway else timeout_expr
        w.line(f"{conn}->{flush}(buffer, {move_fn}(parts.source), correlation, {pending_timeout});")
        w.line(f"return {move_fn}(parts.sink);")
    return w.text().rstrip("\n")


def emit_outbound_response_internal(
    leaf: RpcLeaf,
    *,
    root_name: str,
    codec: str,
    config_ns: str,
    type_ns: str,
    style: CodeStyle,
    name_prefix: str,
) -> str:
    cspan = cfg_cview(config_ns, style)
    slot_t = cfg_element(config_ns, style)
    err_ty = error_type(config_ns, style)
    ok = error_ok(config_ns, style)
    names = Names(style)
    finalize = names.connector_fn("finalize_pending_message")
    release = names.connector_fn("release_message_buffer")
    complete_err = names.connector_fn("set_error")
    set_value = names.connector_fn("set_value")
    sink_mem = member_name("source", style)
    connector_mem = member_name("connector", style)
    conn = connector_mem
    method = leaf_internal_receive(leaf, style, name_prefix)

    w = Writer.c_family()
    with w.block(
        f"{err_ty} {root_name}::{method}({slot_t}& slot, {cspan}& buffer) {{",
        "}",
    ):
        if isinstance(leaf.returns, VoidType):
            w.line("(void)buffer;")
            w.line(f"slot.{sink_mem}.{set_value}();")
            w.line(f"{conn}->{finalize}(slot);")
            w.line(f"{conn}->{release}();")
            w.line(f"return {ok};")
        else:
            assert leaf.returns is not None
            rty = qualified_cpp_type(leaf.returns, config_ns, type_ns, style)
            decode = decode_expr(leaf.returns, codec, name_prefix, "value", "buffer")
            w.line(f"{rty} value{{}};")
            with w.block(f"if (auto err = {decode}; err != {ok}) {{", "}"):
                w.line(f"slot.{sink_mem}.{complete_err}(err);")
                w.line(f"{conn}->{finalize}(slot);")
                w.line(f"{conn}->{release}();")
                w.line("return err;")
            w.line(f"slot.{sink_mem}.{set_value}(value);")
            w.line(f"{conn}->{finalize}(slot);")
            w.line(f"{conn}->{release}();")
            w.line(f"return {ok};")
    return w.text().rstrip("\n")


def emit_outbound_on_package(
    proto: OutboundProtocol,
    *,
    root_name: str,
    codec: str,
    config_ns: str,
    style: CodeStyle,
    name_prefix: str,
) -> str:
    cspan = cfg_cview(config_ns, style)
    err_ty = error_type(config_ns, style)
    ok = error_ok(config_ns, style)
    api_not_bound = make_error("api_not_bound", config_ns, style)
    no_pending = make_error("no_pending_message_slot", config_ns, style)
    invalid_call_id = make_error("invalid_call_id", config_ns, style)
    on_package = glue_func("on_package", style, name_prefix)
    get_pending = Names(style).connector_fn("get_pending_message")
    connector_mem = member_name("connector", style)
    conn = connector_mem
    call_id_width = proto.width
    call_id_ty = f"u{call_id_width}"
    u16_t = cfg_sym("types", "u16_type", config_ns, style)
    call_id_out_ty = cfg_sym("types", f"{call_id_ty}_type", config_ns, style)
    decode_corr = decode_expr(PrimitiveType("u16"), codec, name_prefix, "correlation", "buffer")
    decode_call = decode_expr(PrimitiveType(call_id_ty), codec, name_prefix, "call_id", "buffer")

    w = Writer.c_family()
    with w.block(f"{err_ty} {root_name}::{on_package}({cspan}& buffer) {{", "}"):
        w.line(f"if ({conn} == nullptr) return {api_not_bound};")
        w.line(f"{u16_t} correlation = 0;")
        w.line(f"{call_id_out_ty} call_id = 0;")
        w.line(f"if (auto err = {decode_corr}; err != {ok}) return err;")
        w.line(f"if (auto err = {decode_call}; err != {ok}) return err;")
        w.line(f"auto* slot = {conn}->{get_pending}(correlation);")
        w.line(f"if (slot == nullptr) return {no_pending};")
        w.line()
        with w.block("switch (call_id) {", "}"):
            for leaf in proto.dispatch:
                tag = proto.ids[leaf.fqn]
                receive = leaf_internal_receive(leaf, style, name_prefix)
                w.line(f"case {format_enum_tag(tag, call_id_width)}:")
                with w.indent():
                    w.line(f"return {receive}(*slot, buffer);")
            w.line("default:")
            with w.indent():
                w.line(f"return {invalid_call_id};")
    return w.text().rstrip("\n")


def emit_inbound_flush(*, root_name: str, style: CodeStyle, name_prefix: str) -> str:
    flush = glue_func("flush_replies", style, name_prefix)
    queued = member_name("queued_replies", style)
    flushing = member_name("flushing_replies", style)
    w = Writer.c_family()
    with w.block(f"void {root_name}::{flush}() {{", "}"):
        w.line(f"if ({flushing}) return;")
        w.line(f"{flushing} = true;")
        with w.block("while (!" + queued + ".empty()) {", "}"):
            w.line(f"if (!{queued}.front()()) break;")
            w.line(f"{queued}.pop_front();")
        w.line(f"{flushing} = false;")
    return w.text().rstrip("\n")


def emit_inbound_request_internal(
    leaf: RpcLeaf,
    *,
    root_name: str,
    codec: str,
    config_ns: str,
    type_ns: str,
    style: CodeStyle,
    name_prefix: str,
    call_id_width: int,
    call_id: int,
) -> str:
    cspan = cfg_cview(config_ns, style)
    u16_t = cfg_sym("types", "u16_type", config_ns, style)
    err_ty = error_type(config_ns, style)
    ok = error_ok(config_ns, style)
    names = Names(style)
    prepare = names.connector_fn("prepare_message_buffer")
    release = names.connector_fn("release_message_buffer")
    flush = names.connector_fn("flush_message_buffer")
    connector_mem = member_name("connector", style)
    conn = connector_mem
    receive = leaf_internal_receive(leaf, style, name_prefix)
    call_id_ty = f"u{call_id_width}"
    call_id_lit = format_enum_tag(call_id, call_id_width)
    size_t = cfg_sym("types", "size_type", config_ns, style)
    parts = leaf.fqn.split(".")
    path = parts[:-1]
    method = func_name(leaf.name, style)
    dispatch = f"{getter_chain(path, style)}.{method}" if path else method

    needs_reply = not leaf.oneway
    void_reply = isinstance(leaf.returns, VoidType)
    reply = leaf_internal_reply(leaf, style, name_prefix)
    hold = names.connector_fn("hold_inbound")
    release_hold = names.connector_fn("release_inbound")
    flush_replies = glue_func("flush_replies", style, name_prefix)
    pending = member_name("pending_handlers", style)
    queued = member_name("queued_replies", style)
    pending_ty = member_name("handler_pending", style)
    move_fn = cfg_sym("functions", "move", config_ns, style)
    sink_ty = cfg_sym("classes", "result_sink_type", config_ns, style)
    bool_ty = cfg_sym("types", "bool_type", config_ns, style)
    value_ty = "void" if void_reply or leaf.returns is None else qualified_cpp_type(leaf.returns, config_ns, type_ns, style)
    w = Writer.c_family()
    with w.block(
        f"{err_ty} {root_name}::{receive}({u16_t} correlation, {cspan}& buffer) {{",
        "}",
    ):
        if not needs_reply:
            w.line("(void)correlation;")
        if not leaf.args:
            w.line("(void)buffer;")
        if leaf.args:
            w.line()
        for n, t in leaf.args:
            ty = qualified_cpp_type(t, config_ns, type_ns, style)
            arg = func_name(n, style)
            decode = decode_expr(t, codec, name_prefix, arg, "buffer")
            w.line(f"{ty} {arg}{{}};")
            w.line(f"if (auto err = {decode}; err != {ok}) return err;")
        args = method_args(leaf, style)
        if leaf.args:
            w.line()
        to_result = cfg_sym("functions", "native_async_to_result", config_ns, style)
        w.line(f"auto sink = {to_result}<{value_ty}>({dispatch}({args}));")
        w.line(f"{conn}->{release}();")
        w.line(f"{bool_ty} done = false;")
        with w.block(f"struct pending_handler : {pending_ty} {{", "};"):
            w.line(f"{root_name}* self = nullptr;")
            w.line(f"{u16_t} correlation = 0;")
            w.line(f"{sink_ty}<{value_ty}> sink;")
            w.line(f"{bool_ty} finished = false;")
            w.line(f"{bool_ty} held = false;")
            w.line(f"{bool_ty}* done = nullptr;")
            w.line("void drop() {")
            with w.indent():
                w.line(f"auto& items = self->{pending};")
                w.line("for (auto it = items.begin(); it != items.end(); ++it) {")
                with w.indent():
                    w.line("if (it->get() == this) { items.erase(it); return; }")
                w.line("}")
            w.line("}")
            if needs_reply and not void_reply:
                w.line(f"void on_value({value_ty} const& value) {{")
                with w.indent():
                    w.line("if (finished) return;")
                    w.line("finished = true;")
                    w.line("if (done != nullptr) *done = true;")
                    w.line(f"auto* owner = self;")
                    w.line(f"auto corr = correlation;")
                    w.line(f"auto copied = value;")
                    w.line(f"owner->{queued}.push_back([owner, corr, copied]() {{ return owner->{reply}(corr, copied); }});")
                    w.line("drop();")
                    w.line(f"owner->{flush_replies}();")
                w.line("}")
            elif needs_reply:
                w.line("void on_value() {")
                with w.indent():
                    w.line("if (finished) return;")
                    w.line("finished = true;")
                    w.line("if (done != nullptr) *done = true;")
                    w.line("auto* owner = self;")
                    w.line("auto corr = correlation;")
                    w.line(f"owner->{queued}.push_back([owner, corr]() {{ return owner->{reply}(corr); }});")
                    w.line("drop();")
                    w.line(f"owner->{flush_replies}();")
                w.line("}")
            else:
                w.line("void on_value() { finish(); }")
                w.line("void finish() {")
                with w.indent():
                    w.line("if (finished) return;")
                    w.line("finished = true;")
                    w.line("if (done != nullptr) *done = true;")
                    w.line("auto* owner = self;")
                    w.line("bool resume = held;")
                    w.line("drop();")
                    w.line(f"if (resume) owner->{conn}->{release_hold}();")
                w.line("}")
            w.line(f"void on_error({error_type(config_ns, style)}) {{")
            with w.indent():
                w.line("if (finished) return;")
                w.line("finished = true;")
                w.line("if (done != nullptr) *done = true;")
                w.line("auto* owner = self;")
                if needs_reply:
                    w.line("(void)owner;")
                    w.line("drop();")
                else:
                    w.line("bool resume = held;")
                    w.line("drop();")
                    w.line(f"if (resume) owner->{conn}->{release_hold}();")
            w.line("}")
        w.line("auto node = std::make_unique<pending_handler>();")
        w.line("node->self = this;")
        w.line("node->correlation = correlation;")
        w.line(f"node->sink = {move_fn}(sink);")
        w.line("node->done = &done;")
        w.line("auto* observed = node.get();")
        w.line(f"{pending}.push_back({move_fn}(node));")
        make_fn = cfg_sym("functions", "make_function", config_ns, style)
        w.line(f"observed->sink.{names.connector_fn('on_result')}({make_fn}(*observed, &pending_handler::on_value));")
        w.line(f"observed->sink.{names.connector_fn('on_error')}({make_fn}(*observed, &pending_handler::on_error));")
        w.line("if (!done) observed->done = nullptr;")
        if not needs_reply:
            with w.block("if (!done) {", "}"):
                w.line("observed->held = true;")
                w.line(f"{conn}->{hold}();")
        w.line(f"return {ok};")
    if not needs_reply:
        return w.text().rstrip("\n")
    w.line()
    reply_params = f"{u16_t} correlation" if void_reply else f"{u16_t} correlation, {value_ty} const& reply"
    with w.block(f"{bool_ty} {root_name}::{reply}({reply_params}) {{", "}"):
        w.line(f"auto* prepared = {conn}->{prepare}();")
        w.line("if (prepared == nullptr) return false;")
        w.line("auto& message_buffer = *prepared;")
        w.line("auto body_probe = message_buffer.view(message_buffer.size(), 0);")
        w.line(f"if (auto err = {check_encode_expr(PrimitiveType('u16'), 'message_buffer', 'body_probe', 'correlation', codec, name_prefix)}; err != {ok}) return true;")
        w.line(f"if (auto err = {check_encode_expr(PrimitiveType(call_id_ty), 'message_buffer', 'body_probe', call_id_lit, codec, name_prefix)}; err != {ok}) return true;")
        if not void_reply:
            assert leaf.returns is not None
            w.line(f"if (auto err = {check_encode_expr(leaf.returns, 'message_buffer', 'body_probe', 'reply', codec, name_prefix)}; err != {ok}) return true;")
        w.line(f"{size_t} const body_len = message_buffer.size();")
        w.line("auto size_probe = message_buffer.view(message_buffer.size(), 0);")
        w.line(f"if (auto err = {check_encode_expr(PrimitiveType('size'), 'message_buffer', 'size_probe', 'body_len', codec, name_prefix)}; err != {ok}) return true;")
        w.line("auto out_buffer = message_buffer.view(0, message_buffer.size());")
        w.line(f"{encode_expr(PrimitiveType('size'), 'out_buffer', 'body_len', codec, name_prefix)};")
        w.line(f"{encode_expr(PrimitiveType('u16'), 'out_buffer', 'correlation', codec, name_prefix)};")
        w.line(f"{encode_expr(PrimitiveType(call_id_ty), 'out_buffer', call_id_lit, codec, name_prefix)};")
        if not void_reply:
            assert leaf.returns is not None
            w.line(f"{encode_expr(leaf.returns, 'out_buffer', 'reply', codec, name_prefix)};")
        w.line(f"{conn}->{flush}(out_buffer);")
        w.line("return true;")
    return w.text().rstrip("\n")


def emit_inbound_on_package(
    proto: InboundProtocol,
    *,
    root_name: str,
    codec: str,
    config_ns: str,
    style: CodeStyle,
    name_prefix: str,
) -> str:
    cspan = cfg_cview(config_ns, style)
    err_ty = error_type(config_ns, style)
    ok = error_ok(config_ns, style)
    api_not_bound = make_error("api_not_bound", config_ns, style)
    invalid_call_id = make_error("invalid_call_id", config_ns, style)
    on_package = glue_func("on_package", style, name_prefix)
    connector_mem = member_name("connector", style)
    call_id_width = proto.width
    call_id_ty = f"u{call_id_width}"
    u16_t = cfg_sym("types", "u16_type", config_ns, style)
    call_id_out_ty = cfg_sym("types", f"{call_id_ty}_type", config_ns, style)
    decode_corr = decode_expr(PrimitiveType("u16"), codec, name_prefix, "correlation", "buffer")
    decode_call = decode_expr(PrimitiveType(call_id_ty), codec, name_prefix, "call_id", "buffer")

    w = Writer.c_family()
    with w.block(f"{err_ty} {root_name}::{on_package}({cspan}& buffer) {{", "}"):
        w.line(f"if ({connector_mem} == nullptr) return {api_not_bound};")
        w.line(f"{u16_t} correlation = 0;")
        w.line(f"{call_id_out_ty} call_id = 0;")
        w.line(f"if (auto err = {decode_corr}; err != {ok}) return err;")
        w.line(f"if (auto err = {decode_call}; err != {ok}) return err;")
        w.line()
        with w.block("switch (call_id) {", "}"):
            for leaf in proto.dispatch:
                tag = proto.ids[leaf.fqn]
                receive = leaf_internal_receive(leaf, style, name_prefix)
                w.line(f"case {format_enum_tag(tag, call_id_width)}:")
                with w.indent():
                    w.line(f"return {receive}(correlation, buffer);")
            w.line("default:")
            with w.indent():
                w.line(f"return {invalid_call_id};")
    return w.text().rstrip("\n")
