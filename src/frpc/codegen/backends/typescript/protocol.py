from frpc.codegen.backends.typescript.idents import dispatch, glue, internal_receive, internal_send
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
                w.line(f"const value = {decode_call(leaf.returns, codec, name_prefix, 'buffer')};")
                w.line(f"slot.source.{names.config_fn('set_value')}(value);")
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
        w.line(f"const correlation = {decode_prim('u16', codec, name_prefix, 'buffer')};")
        w.line(f"const call_id = {decode_prim(f'u{width}', codec, name_prefix, 'buffer')};")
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
                    w.line(f"const {names.field(n)} = {decode_call(t, codec, name_prefix, 'buffer')};")
                w.line("")
            args = ", ".join((names.field(n) for n, _ in leaf.args))
            target = dispatch(names, leaf)
            if leaf.oneway:
                w.line(f"{target}({args});")
                w.line("const connector = this._connector;")
                w.line("assert(connector !== null);")
                w.line(f"connector.{names.connector_fn('release_message_buffer')}();")
                w.line(f"return {names.config_fn('make_error_ok')}();")
            else:
                if isinstance(leaf.returns, VoidType):
                    w.line(f"{target}({args});")
                else:
                    w.line(f"const reply = {target}({args});")
                w.line("")
                w.line("const connector = this._connector;")
                w.line("assert(connector !== null);")
                w.line(f"connector.{names.connector_fn('release_message_buffer')}();")
                w.line(f"const message_buffer = connector.{names.connector_fn('prepare_message_buffer')}();")
                w.line(f"if (message_buffer === null) return {names.config_fn('make_error_buffer_busy')}();")
                w.line("let body_probe = message_buffer.view(message_buffer.size(), 0);")
                checks = [check_encode_prim("u16", codec, name_prefix, "message_buffer", "body_probe", "correlation"), check_encode_prim(f"u{width}", codec, name_prefix, "message_buffer", "body_probe", call_id)]
                if not isinstance(leaf.returns, VoidType):
                    assert leaf.returns is not None
                    checks.append(check_encode_call(leaf.returns, codec, name_prefix, "message_buffer", "body_probe", "reply"))
                checked_decl = "let "
                for call in checks:
                    w.line(f"{checked_decl}checked = {call};")
                    checked_decl = ""
                    w.line("body_probe = checked[1];")
                    w.line(f"if (checked[0] !== {names.config_fn('make_error_ok')}()) return checked[0];")
                w.line("")
                w.line("const body_len = message_buffer.size();")
                w.line("let size_probe = message_buffer.view(message_buffer.size(), 0);")
                w.line(f"const size_checked = {check_encode_prim('size', codec, name_prefix, 'message_buffer', 'size_probe', 'body_len')};")
                w.line("size_probe = size_checked[1];")
                w.line(f"if (size_checked[0] !== {names.config_fn('make_error_ok')}()) return size_checked[0];")
                w.line("")
                w.line("const out_buffer = message_buffer.view(0, message_buffer.size());")
                w.line(f"{encode_prim('size', codec, name_prefix, 'out_buffer', 'body_len')};")
                w.line(f"{encode_prim('u16', codec, name_prefix, 'out_buffer', 'correlation')};")
                w.line(f"{encode_prim(f'u{width}', codec, name_prefix, 'out_buffer', call_id)};")
                if not isinstance(leaf.returns, VoidType):
                    assert leaf.returns is not None
                    w.line(f"{encode_call(leaf.returns, codec, name_prefix, 'out_buffer', 'reply')};")
                w.line("")
                w.line(f"const flush_err = connector.{names.connector_fn('flush_message_buffer')}(out_buffer);")
                w.line(f"if (flush_err !== {names.config_fn('make_error_ok')}()) return flush_err;")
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
        w.line(f"const correlation = {decode_prim('u16', codec, name_prefix, 'buffer')};")
        w.line(f"const call_id = {decode_prim(f'u{width}', codec, name_prefix, 'buffer')};")
        w.line("")
        with w.block("switch (call_id) {", "}"):
            for leaf in proto.dispatch:
                w.line(f"case {format_enum_tag(ids[leaf.fqn], width)}:")
                with w.indent():
                    w.line(f"return this.{internal_receive(names, leaf, name_prefix)}(correlation, buffer);")
            w.line("default:")
            with w.indent():
                w.line(f"return {names.config_fn('make_error_invalid_call_id')}();")
