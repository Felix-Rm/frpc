from frpc.codegen.backends.typescript.idents import dispatch, glue, internal_receive, internal_reply, internal_send
from frpc.codegen.backends.typescript.types import ts_type
from frpc.codegen.codec_names import check_decode_call, check_decode_prim, check_encode_call, check_encode_prim, decode_call, decode_prim, encode_call, encode_prim
from frpc.codegen.names import Names
from frpc.codegen.writer import Writer
from frpc.ir.hashutil import format_enum_tag
from frpc.ir.model import Ir
from frpc.ir.protocol import build_inbound_protocol, build_outbound_protocol
from frpc.ir.typespec import VoidType


def emit_outbound_runtime(names: Names, ir: Ir, codec: str, name_prefix: str, w: Writer) -> None:
    proto = build_outbound_protocol(ir)
    width, ids = proto.width, proto.ids
    for proc in proto.sends:
        leaf = proc.leaf
        params = ", ".join((f"{names.field(n)}: {ts_type(names, t)}" for n, t in leaf.args))
        if leaf.oneway or isinstance(leaf.returns, VoidType):
            ret = f"{names.config_class('result_sink_type')}<void>"
        else:
            ret = f"{names.config_class('result_sink_type')}<{ts_type(names, leaf.returns)}>"
        send = internal_send(names, leaf, name_prefix)
        call_id = format_enum_tag(proc.call_id, proc.width)
        timeout = str(proc.timeout_ms)
        result_ty = "void" if leaf.oneway or isinstance(leaf.returns, VoidType) else ts_type(names, leaf.returns)
        with w.block(f"{send}({params}): {ret} {{", "}"):
            w.line(f"const parts = {names.config_fn('make_result')}<{result_ty}>();")
            w.line("const connector = this._connector;")
            with w.block("if (connector === null) {", "}"):
                w.line(f"parts.source.{names.config_fn('set_error')}({names.config_fn('make_error_api_not_bound')}());")
                w.line("return parts.sink;")
            w.line(f"const message_buffer = connector.{names.connector_fn('prepare_message_buffer')}();")
            with w.block("if (message_buffer === null) {", "}"):
                w.line(f"parts.source.{names.config_fn('set_error')}({names.config_fn('make_error_buffer_busy')}());")
                w.line("return parts.sink;")
            w.line("")
            if leaf.oneway:
                w.line("const correlation = 0;")
            else:
                w.line(f"const correlation = connector.{names.connector_fn('create_correlation')}();")
            w.line("")
            w.line("let body_probe = message_buffer.view(message_buffer.size(), 0);")
            checks = [check_encode_prim("u16", codec, name_prefix, "message_buffer", "body_probe", "correlation"), check_encode_prim(f"u{width}", codec, name_prefix, "message_buffer", "body_probe", call_id)]
            for n, t in leaf.args:
                checks.append(check_encode_call(t, codec, name_prefix, "message_buffer", "body_probe", names.field(n)))
            checked_decl = "let "
            for call in checks:
                w.line(f"{checked_decl}checked = {call};")
                checked_decl = ""
                w.line("body_probe = checked[1];")
                with w.block(f"if (checked[0] !== {names.config_fn('make_error_ok')}()) {{", "}"):
                    w.line(f"parts.source.{names.config_fn('set_error')}(checked[0]);")
                    w.line("return parts.sink;")
            w.line("")
            w.line("const body_len = message_buffer.size();")
            w.line("let size_probe = message_buffer.view(message_buffer.size(), 0);")
            w.line(f"const size_checked = {check_encode_prim('size', codec, name_prefix, 'message_buffer', 'size_probe', 'body_len')};")
            w.line("size_probe = size_checked[1];")
            with w.block(f"if (size_checked[0] !== {names.config_fn('make_error_ok')}()) {{", "}"):
                w.line(f"parts.source.{names.config_fn('set_error')}(size_checked[0]);")
                w.line("return parts.sink;")
            w.line("")
            w.line("const buffer = message_buffer.view(0, message_buffer.size());")
            w.line(f"{encode_prim('size', codec, name_prefix, 'buffer', 'body_len')};")
            w.line(f"{encode_prim('u16', codec, name_prefix, 'buffer', 'correlation')};")
            w.line(f"{encode_prim(f'u{width}', codec, name_prefix, 'buffer', call_id)};")
            for n, t in leaf.args:
                w.line(f"{encode_call(t, codec, name_prefix, 'buffer', names.field(n))};")
            w.line("")
            w.line(f"connector.{names.connector_fn('flush_message_buffer')}(buffer, parts.source, correlation, {timeout});")
            w.line("return parts.sink;")
        w.line("")
        if leaf.oneway:
            continue
        receive = internal_receive(names, leaf, name_prefix)
        with w.block(f"{receive}(slot: {names.config_class('active_call_buffer_type')}.{names.config_class('element_type')}, buffer: {names.config_class('message_buffer_type')}.{names.config_class('const_view_type')}): {names.config_class('error_type')} {{", "}"):
            if isinstance(leaf.returns, VoidType):
                w.line("void buffer;")
                w.line(f"slot.source.{names.config_fn('set_value')}();")
                w.line("const connector = this._connector;")
                w.line("assert(connector !== null);")
                w.line(f"connector.{names.connector_fn('finalize_pending_message')}(slot);")
                w.line(f"connector.{names.connector_fn('release_message_buffer')}();")
                w.line(f"return {names.config_fn('make_error_ok')}();")
            else:
                assert leaf.returns is not None
                w.line("const check_buffer = buffer.subview(0);")
                w.line(f"const err = {check_decode_call(leaf.returns, codec, name_prefix, 'check_buffer')};")
                with w.block(f"if (err !== {names.config_fn('make_error_ok')}()) {{", "}"):
                    w.line(f"slot.source.{names.config_fn('set_error')}(err);")
                    w.line("const connector = this._connector;")
                    w.line("assert(connector !== null);")
                    w.line(f"connector.{names.connector_fn('finalize_pending_message')}(slot);")
                    w.line(f"connector.{names.connector_fn('release_message_buffer')}();")
                    w.line("return err;")
                w.line(f"const decoded = {decode_call(leaf.returns, codec, name_prefix, 'buffer')};")
                with w.block(f"if (decoded[1] !== {names.config_fn('make_error_ok')}()) {{", "}"):
                    w.line(f"slot.source.{names.config_fn('set_error')}(decoded[1]);")
                    w.line("const connector = this._connector;")
                    w.line("assert(connector !== null);")
                    w.line(f"connector.{names.connector_fn('finalize_pending_message')}(slot);")
                    w.line(f"connector.{names.connector_fn('release_message_buffer')}();")
                    w.line("return decoded[1];")
                w.line(f"slot.source.{names.config_fn('set_value')}(decoded[0]);")
                w.line("const connector = this._connector;")
                w.line("assert(connector !== null);")
                w.line(f"connector.{names.connector_fn('finalize_pending_message')}(slot);")
                w.line(f"connector.{names.connector_fn('release_message_buffer')}();")
                w.line(f"return {names.config_fn('make_error_ok')}();")
        w.line("")
    with w.block(f"{glue(names, 'attach', name_prefix)}(connector: Connector): void {{", "}"):
        w.line("this._connector = connector;")
    w.line("")
    with w.block(f"{glue(names, 'on_package', name_prefix)}(buffer: {names.config_class('message_buffer_type')}.{names.config_class('const_view_type')}): {names.config_class('error_type')} {{", "}"):
        w.line("const connector = this._connector;")
        w.line(f"if (connector === null) return {names.config_fn('make_error_api_not_bound')}();")
        w.line("const check_buffer = buffer.subview(0);")
        w.line(f"let err = {check_decode_prim('u16', codec, name_prefix, 'check_buffer')};")
        w.line(f"if (err !== {names.config_fn('make_error_ok')}()) return err;")
        w.line(f"err = {check_decode_prim(f'u{width}', codec, name_prefix, 'check_buffer')};")
        w.line(f"if (err !== {names.config_fn('make_error_ok')}()) return err;")
        w.line(f"const correlationDecoded = {decode_prim('u16', codec, name_prefix, 'buffer')};")
        w.line(f"if (correlationDecoded[1] !== {names.config_fn('make_error_ok')}()) return correlationDecoded[1];")
        w.line("const correlation = correlationDecoded[0];")
        w.line(f"const callIdDecoded = {decode_prim(f'u{width}', codec, name_prefix, 'buffer')};")
        w.line(f"if (callIdDecoded[1] !== {names.config_fn('make_error_ok')}()) return callIdDecoded[1];")
        w.line("const call_id = callIdDecoded[0];")
        w.line(f"const slot = connector.{names.connector_fn('get_pending_message')}(correlation);")
        w.line(f"if (slot === null) return {names.config_fn('make_error_no_pending_message_slot')}();")
        w.line("")
        with w.block("switch (call_id) {", "}"):
            for leaf in proto.dispatch:
                w.line(f"case {format_enum_tag(ids[leaf.fqn], width)}:")
                with w.indent():
                    w.line(f"return this.{internal_receive(names, leaf, name_prefix)}(slot, buffer);")
            w.line("default:")
            with w.indent():
                w.line(f"return {names.config_fn('make_error_invalid_call_id')}();")


def emit_inbound_runtime(names: Names, ir: Ir, codec: str, name_prefix: str, w: Writer) -> None:
    proto = build_inbound_protocol(ir)
    width, ids = proto.width, proto.ids
    for proc in proto.handles:
        leaf = proc.leaf
        receive = internal_receive(names, leaf, name_prefix)
        call_id = format_enum_tag(proc.call_id, proc.width)
        reply = internal_reply(names, leaf, name_prefix)
        void_reply = isinstance(leaf.returns, VoidType)
        with w.block(f"{receive}(correlation: number, buffer: {names.config_class('message_buffer_type')}.{names.config_class('const_view_type')}): {names.config_class('error_type')} {{", "}"):
            if leaf.oneway:
                w.line("void correlation;")
            if not leaf.args:
                w.line("void buffer;")
            if leaf.args:
                w.line("")
                w.line("const check_buffer = buffer.subview(0);")
                err_decl = "let "
                for _n, t in leaf.args:
                    w.line(f"{err_decl}err = {check_decode_call(t, codec, name_prefix, 'check_buffer')};")
                    err_decl = ""
                    w.line(f"if (err !== {names.config_fn('make_error_ok')}()) return err;")
                for n, t in leaf.args:
                    w.line(f"const {names.field(n)}Decoded = {decode_call(t, codec, name_prefix, 'buffer')};")
                    w.line(f"if ({names.field(n)}Decoded[1] !== {names.config_fn('make_error_ok')}()) return {names.field(n)}Decoded[1];")
                    w.line(f"const {names.field(n)} = {names.field(n)}Decoded[0];")
                w.line("")
            args = ", ".join((names.field(n) for n, _ in leaf.args))
            target = dispatch(names, leaf)
            w.line(f"const sink = {names.config_fn('native_async_to_result')}({target}({args}));")
            w.line("const connector = this._connector;")
            w.line("assert(connector !== null);")
            w.line(f"connector.{names.connector_fn('release_message_buffer')}();")
            w.line("let done = false;")
            w.line("let held = false;")
            w.line("this._pending_sinks.push(sink);")
            if leaf.oneway:
                with w.block("const finish = (): void => {", "};"):
                    w.line("if (done) return;")
                    w.line("done = true;")
                    w.line("const index = this._pending_sinks.indexOf(sink);")
                    w.line("if (index >= 0) this._pending_sinks.splice(index, 1);")
                    with w.block("if (held) {", "}"):
                        w.line(f"connector.{names.connector_fn('release_inbound')}();")
                w.line(f"sink.{names.config_fn('on_result')}(finish);")
                w.line(f"sink.{names.config_fn('on_error')}(finish);")
                with w.block("if (!done) {", "}"):
                    w.line("held = true;")
                    w.line(f"connector.{names.connector_fn('hold_inbound')}();")
            else:
                with w.block("const onResult = (value?: unknown): void => {", "};"):
                    w.line("if (done) return;")
                    w.line("done = true;")
                    w.line("const index = this._pending_sinks.indexOf(sink);")
                    w.line("if (index >= 0) this._pending_sinks.splice(index, 1);")
                    if void_reply:
                        w.line(f"this._queued_replies.push(() => this.{reply}(correlation));")
                    else:
                        reply_ty = ts_type(names, leaf.returns)
                        w.line(f"this._queued_replies.push(() => this.{reply}(correlation, value as {reply_ty}));")
                    w.line(f"this.{glue(names, 'flush_replies', name_prefix)}();")
                with w.block("const onError = (_err: unknown): void => {", "};"):
                    w.line("if (done) return;")
                    w.line("done = true;")
                    w.line("const index = this._pending_sinks.indexOf(sink);")
                    w.line("if (index >= 0) this._pending_sinks.splice(index, 1);")
                w.line(f"sink.{names.config_fn('on_result')}(onResult);")
                w.line(f"sink.{names.config_fn('on_error')}(onError);")
            w.line(f"return {names.config_fn('make_error_ok')}();")
        w.line("")
        if leaf.oneway:
            continue
        reply_ty = "void" if void_reply else ts_type(names, leaf.returns)
        reply_params = "correlation: number" if void_reply else f"correlation: number, reply: {reply_ty}"
        with w.block(f"{reply}({reply_params}): boolean {{", "}"):
            w.line("const connector = this._connector;")
            w.line("assert(connector !== null);")
            w.line(f"const message_buffer = connector.{names.connector_fn('prepare_message_buffer')}();")
            w.line("if (message_buffer === null) return false;")
            w.line("let body_probe = message_buffer.view(message_buffer.size(), 0);")
            checks = [check_encode_prim("u16", codec, name_prefix, "message_buffer", "body_probe", "correlation"), check_encode_prim(f"u{width}", codec, name_prefix, "message_buffer", "body_probe", call_id)]
            if not void_reply:
                assert leaf.returns is not None
                checks.append(check_encode_call(leaf.returns, codec, name_prefix, "message_buffer", "body_probe", "reply"))
            checked_decl = "let "
            for call in checks:
                w.line(f"{checked_decl}checked = {call};")
                checked_decl = ""
                w.line("body_probe = checked[1];")
                w.line(f"if (checked[0] !== {names.config_fn('make_error_ok')}()) return true;")
            w.line("const body_len = message_buffer.size();")
            w.line("let size_probe = message_buffer.view(message_buffer.size(), 0);")
            w.line(f"const size_checked = {check_encode_prim('size', codec, name_prefix, 'message_buffer', 'size_probe', 'body_len')};")
            w.line("size_probe = size_checked[1];")
            w.line(f"if (size_checked[0] !== {names.config_fn('make_error_ok')}()) return true;")
            w.line("const out_buffer = message_buffer.view(0, message_buffer.size());")
            w.line(f"{encode_prim('size', codec, name_prefix, 'out_buffer', 'body_len')};")
            w.line(f"{encode_prim('u16', codec, name_prefix, 'out_buffer', 'correlation')};")
            w.line(f"{encode_prim(f'u{width}', codec, name_prefix, 'out_buffer', call_id)};")
            if not void_reply:
                assert leaf.returns is not None
                w.line(f"{encode_call(leaf.returns, codec, name_prefix, 'out_buffer', 'reply')};")
            w.line(f"connector.{names.connector_fn('flush_message_buffer')}(out_buffer);")
            w.line("return true;")
        w.line("")
    with w.block(f"{glue(names, 'flush_replies', name_prefix)}(): void {{", "}"):
        w.line("if (this._flushing) return;")
        w.line("this._flushing = true;")
        w.line("try {")
        with w.indent():
            with w.block("while (this._queued_replies.length !== 0) {", "}"):
                w.line("const send = this._queued_replies[0];")
                w.line("if (send === undefined || !send()) return;")
                w.line("this._queued_replies.shift();")
        w.line("} finally {")
        with w.indent():
            w.line("this._flushing = false;")
        w.line("}")
    w.line("")
    with w.block(f"{glue(names, 'attach', name_prefix)}(connector: Connector): void {{", "}"):
        w.line("this._connector = connector;")
    w.line("")
    with w.block(f"{glue(names, 'on_package', name_prefix)}(buffer: {names.config_class('message_buffer_type')}.{names.config_class('const_view_type')}): {names.config_class('error_type')} {{", "}"):
        w.line("const connector = this._connector;")
        w.line(f"if (connector === null) return {names.config_fn('make_error_api_not_bound')}();")
        w.line("const check_buffer = buffer.subview(0);")
        w.line(f"let err = {check_decode_prim('u16', codec, name_prefix, 'check_buffer')};")
        w.line(f"if (err !== {names.config_fn('make_error_ok')}()) return err;")
        w.line(f"err = {check_decode_prim(f'u{width}', codec, name_prefix, 'check_buffer')};")
        w.line(f"if (err !== {names.config_fn('make_error_ok')}()) return err;")
        w.line(f"const correlationDecoded = {decode_prim('u16', codec, name_prefix, 'buffer')};")
        w.line(f"if (correlationDecoded[1] !== {names.config_fn('make_error_ok')}()) return correlationDecoded[1];")
        w.line("const correlation = correlationDecoded[0];")
        w.line(f"const callIdDecoded = {decode_prim(f'u{width}', codec, name_prefix, 'buffer')};")
        w.line(f"if (callIdDecoded[1] !== {names.config_fn('make_error_ok')}()) return callIdDecoded[1];")
        w.line("const call_id = callIdDecoded[0];")
        w.line("")
        with w.block("switch (call_id) {", "}"):
            for leaf in proto.dispatch:
                w.line(f"case {format_enum_tag(ids[leaf.fqn], width)}:")
                with w.indent():
                    w.line(f"return this.{internal_receive(names, leaf, name_prefix)}(correlation, buffer);")
            w.line("default:")
            with w.indent():
                w.line(f"return {names.config_fn('make_error_invalid_call_id')}();")
