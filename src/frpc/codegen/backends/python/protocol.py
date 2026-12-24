from frpc.codegen.backends.python.idents import dispatch, glue, ident, internal_receive, internal_send
from frpc.codegen.backends.python.types import py_type
from frpc.codegen.codec_names import check_decode_call, check_decode_prim, check_encode_call, check_encode_prim, decode_call, decode_prim, encode_call, encode_prim
from frpc.codegen.names import Names
from frpc.codegen.writer import Writer
from frpc.ir.hashutil import format_enum_tag
from frpc.ir.model import Ir
from frpc.ir.protocol import build_inbound_protocol, build_outbound_protocol
from frpc.ir.typespec import VoidType


def emit_outbound_runtime(names: Names, ir: Ir, codec: str, name_prefix: str) -> str:
    proto = build_outbound_protocol(ir)
    width, ids = proto.width, proto.ids
    w = Writer.python()
    for proc in proto.sends:
        leaf = proc.leaf
        params = ", ".join((f"{ident(names, n)}: {py_type(names, t)}" for n, t in leaf.args))
        arglist = f", {params}" if params else ""
        if leaf.oneway or isinstance(leaf.returns, VoidType):
            result_t = "None"
        else:
            result_t = py_type(names, leaf.returns)
        ret = f"{names.config_class('result_sink_type')}[{result_t}]"
        send = internal_send(names, leaf, name_prefix)
        call_id = format_enum_tag(proc.call_id, proc.width)
        timeout = str(proc.timeout_ms)
        w.line(f"def {send}(self{arglist}) -> {ret}:")
        with w.indent():
            w.line(f"parts: {names.config_class('result_parts')}[{result_t}] = {names.config_fn('make_result')}()")
            w.line("connector = self._connector")
            w.line("if connector is None:")
            with w.indent():
                w.line(f"parts.source.{names.config_fn('set_error')}({names.config_fn('make_error_api_not_bound')}())")
                w.line("return parts.sink")
            w.line(f"message_buffer = connector.{names.connector_fn('prepare_message_buffer')}()")
            w.line("if message_buffer is None:")
            with w.indent():
                w.line(f"parts.source.{names.config_fn('set_error')}({names.config_fn('make_error_buffer_busy')}())")
                w.line("return parts.sink")
            w.line("")
            if leaf.oneway:
                w.line("correlation = 0")
            else:
                w.line(f"correlation = connector.{names.connector_fn('create_correlation')}()")
            w.line("")
            w.line("body_probe = message_buffer.view(len(message_buffer), 0)")
            checks = [check_encode_prim("u16", codec, name_prefix, "message_buffer", "body_probe", "correlation"), check_encode_prim(f"u{width}", codec, name_prefix, "message_buffer", "body_probe", call_id)]
            for n, t in leaf.args:
                checks.append(check_encode_call(t, codec, name_prefix, "message_buffer", "body_probe", ident(names, n)))
            for call in checks:
                w.line(f"err, body_probe = {call}")
                w.line(f"if err != {names.config_fn('make_error_ok')}():")
                with w.indent():
                    w.line(f"parts.source.{names.config_fn('set_error')}(err)")
                    w.line("return parts.sink")
            w.line("")
            w.line("body_len = len(message_buffer)")
            w.line("size_probe = message_buffer.view(len(message_buffer), 0)")
            w.line(f"err, size_probe = {check_encode_prim('size', codec, name_prefix, 'message_buffer', 'size_probe', 'body_len')}")
            w.line(f"if err != {names.config_fn('make_error_ok')}():")
            with w.indent():
                w.line(f"parts.source.{names.config_fn('set_error')}(err)")
                w.line("return parts.sink")
            w.line("")
            w.line("buffer = message_buffer.view(0, len(message_buffer))")
            w.line(encode_prim("size", codec, name_prefix, "buffer", "body_len"))
            w.line(encode_prim("u16", codec, name_prefix, "buffer", "correlation"))
            w.line(encode_prim(f"u{width}", codec, name_prefix, "buffer", call_id))
            for n, t in leaf.args:
                w.line(encode_call(t, codec, name_prefix, "buffer", ident(names, n)))
            w.line("")
            w.line(f"connector.{names.connector_fn('flush_message_buffer')}(buffer, parts.source, correlation, {timeout})")
            w.line("return parts.sink")
        w.line()
        if leaf.oneway:
            continue
        receive = internal_receive(names, leaf, name_prefix)
        w.line(f"def {receive}(self, slot: {names.config_class('active_call_buffer_type')}.{names.config_class('element_type')}, buffer: {names.config_class('message_buffer_type')}.{names.config_class('const_view_type')}) -> {names.config_class('error_type')}:")
        with w.indent():
            if isinstance(leaf.returns, VoidType):
                w.line("del buffer")
                w.line(f"slot.source.{names.config_fn('set_value')}()")
                w.line("connector = self._connector")
                w.line("assert connector is not None")
                w.line(f"connector.{names.connector_fn('finalize_pending_message')}(slot)")
                w.line(f"connector.{names.connector_fn('release_message_buffer')}()")
                w.line(f"return {names.config_fn('make_error_ok')}()")
            else:
                assert leaf.returns is not None
                w.line("check_buffer = buffer.subview(0)")
                w.line(f"err = {check_decode_call(leaf.returns, codec, name_prefix, 'check_buffer')}")
                w.line(f"if err != {names.config_fn('make_error_ok')}():")
                with w.indent():
                    w.line(f"slot.source.{names.config_fn('set_error')}(err)")
                    w.line("connector = self._connector")
                    w.line("assert connector is not None")
                    w.line(f"connector.{names.connector_fn('finalize_pending_message')}(slot)")
                    w.line(f"connector.{names.connector_fn('release_message_buffer')}()")
                    w.line("return err")
                w.line(f"value = {decode_call(leaf.returns, codec, name_prefix, 'buffer')}")
                w.line(f"slot.source.{names.config_fn('set_value')}(value)")
                w.line("connector = self._connector")
                w.line("assert connector is not None")
                w.line(f"connector.{names.connector_fn('finalize_pending_message')}(slot)")
                w.line(f"connector.{names.connector_fn('release_message_buffer')}()")
                w.line(f"return {names.config_fn('make_error_ok')}()")
        w.line()
    w.line(f"def {glue(names, 'attach', name_prefix)}(self, connector: Connector) -> None:")
    with w.indent():
        w.line("self._connector = connector")
    w.line()
    w.line(f"def {glue(names, 'on_package', name_prefix)}(self, buffer: {names.config_class('message_buffer_type')}.{names.config_class('const_view_type')}) -> {names.config_class('error_type')}:")
    with w.indent():
        w.line("connector = self._connector")
        w.line("if connector is None:")
        with w.indent():
            w.line(f"return {names.config_fn('make_error_api_not_bound')}()")
        w.line("check_buffer = buffer.subview(0)")
        w.line(f"err = {check_decode_prim('u16', codec, name_prefix, 'check_buffer')}")
        w.line(f"if err != {names.config_fn('make_error_ok')}():")
        with w.indent():
            w.line("return err")
        w.line(f"err = {check_decode_prim(f'u{width}', codec, name_prefix, 'check_buffer')}")
        w.line(f"if err != {names.config_fn('make_error_ok')}():")
        with w.indent():
            w.line("return err")
        w.line(f"correlation = {decode_prim('u16', codec, name_prefix, 'buffer')}")
        w.line(f"call_id = {decode_prim(f'u{width}', codec, name_prefix, 'buffer')}")
        w.line(f"slot = connector.{names.connector_fn('get_pending_message')}(correlation)")
        w.line("if slot is None:")
        with w.indent():
            w.line(f"return {names.config_fn('make_error_no_pending_message_slot')}()")
        w.line("")
        w.line("match call_id:")
        with w.indent():
            for leaf in proto.dispatch:
                w.line(f"case {format_enum_tag(ids[leaf.fqn], width)}:")
                with w.indent():
                    w.line(f"return self.{internal_receive(names, leaf, name_prefix)}(slot, buffer)")
            w.line("case _:")
            with w.indent():
                w.line(f"return {names.config_fn('make_error_invalid_call_id')}()")
    w.line()
    return w.text()


def emit_inbound_runtime(names: Names, ir: Ir, codec: str, name_prefix: str) -> str:
    proto = build_inbound_protocol(ir)
    width, ids = proto.width, proto.ids
    w = Writer.python()
    for proc in proto.handles:
        leaf = proc.leaf
        receive = internal_receive(names, leaf, name_prefix)
        call_id = format_enum_tag(proc.call_id, proc.width)
        w.line(f"def {receive}(self, correlation: int, buffer: {names.config_class('message_buffer_type')}.{names.config_class('const_view_type')}) -> {names.config_class('error_type')}:")
        with w.indent():
            if leaf.oneway:
                w.line("del correlation")
            if not leaf.args:
                w.line("del buffer")
            if leaf.args:
                w.line("")
                w.line("check_buffer = buffer.subview(0)")
                for _n, t in leaf.args:
                    w.line(f"err = {check_decode_call(t, codec, name_prefix, 'check_buffer')}")
                    w.line(f"if err != {names.config_fn('make_error_ok')}():")
                    with w.indent():
                        w.line("return err")
                for n, t in leaf.args:
                    w.line(f"{ident(names, n)} = {decode_call(t, codec, name_prefix, 'buffer')}")
            args = ", ".join((ident(names, n) for n, _ in leaf.args))
            target = dispatch(names, leaf)
            if leaf.oneway:
                if leaf.args:
                    w.line("")
                w.line(f"{target}({args})")
                w.line("connector = self._connector")
                w.line("assert connector is not None")
                w.line(f"connector.{names.connector_fn('release_message_buffer')}()")
                w.line(f"return {names.config_fn('make_error_ok')}()")
            else:
                if leaf.args:
                    w.line("")
                if isinstance(leaf.returns, VoidType):
                    w.line(f"{target}({args})")
                else:
                    w.line(f"reply = {target}({args})")
                w.line("")
                w.line("connector = self._connector")
                w.line("assert connector is not None")
                w.line(f"connector.{names.connector_fn('release_message_buffer')}()")
                w.line(f"message_buffer = connector.{names.connector_fn('prepare_message_buffer')}()")
                w.line("if message_buffer is None:")
                with w.indent():
                    w.line(f"return {names.config_fn('make_error_buffer_busy')}()")
                w.line("body_probe = message_buffer.view(len(message_buffer), 0)")
                checks = [check_encode_prim("u16", codec, name_prefix, "message_buffer", "body_probe", "correlation"), check_encode_prim(f"u{width}", codec, name_prefix, "message_buffer", "body_probe", call_id)]
                if not isinstance(leaf.returns, VoidType):
                    assert leaf.returns is not None
                    checks.append(check_encode_call(leaf.returns, codec, name_prefix, "message_buffer", "body_probe", "reply"))
                for call in checks:
                    w.line(f"err, body_probe = {call}")
                    w.line(f"if err != {names.config_fn('make_error_ok')}():")
                    with w.indent():
                        w.line("return err")
                w.line("")
                w.line("body_len = len(message_buffer)")
                w.line("size_probe = message_buffer.view(len(message_buffer), 0)")
                w.line(f"err, size_probe = {check_encode_prim('size', codec, name_prefix, 'message_buffer', 'size_probe', 'body_len')}")
                w.line(f"if err != {names.config_fn('make_error_ok')}():")
                with w.indent():
                    w.line("return err")
                w.line("")
                w.line("out_buffer = message_buffer.view(0, len(message_buffer))")
                w.line(encode_prim("size", codec, name_prefix, "out_buffer", "body_len"))
                w.line(encode_prim("u16", codec, name_prefix, "out_buffer", "correlation"))
                w.line(encode_prim(f"u{width}", codec, name_prefix, "out_buffer", call_id))
                if not isinstance(leaf.returns, VoidType):
                    assert leaf.returns is not None
                    w.line(encode_call(leaf.returns, codec, name_prefix, "out_buffer", "reply"))
                w.line("")
                w.line(f"err = connector.{names.connector_fn('flush_message_buffer')}(out_buffer)")
                w.line(f"if err != {names.config_fn('make_error_ok')}():")
                with w.indent():
                    w.line("return err")
                w.line(f"return {names.config_fn('make_error_ok')}()")
        w.line()
    w.line(f"def {glue(names, 'attach', name_prefix)}(self, connector: Connector) -> None:")
    with w.indent():
        w.line("self._connector = connector")
    w.line()
    w.line(f"def {glue(names, 'on_package', name_prefix)}(self, buffer: {names.config_class('message_buffer_type')}.{names.config_class('const_view_type')}) -> {names.config_class('error_type')}:")
    with w.indent():
        w.line("connector = self._connector")
        w.line("if connector is None:")
        with w.indent():
            w.line(f"return {names.config_fn('make_error_api_not_bound')}()")
        w.line("check_buffer = buffer.subview(0)")
        w.line(f"err = {check_decode_prim('u16', codec, name_prefix, 'check_buffer')}")
        w.line(f"if err != {names.config_fn('make_error_ok')}():")
        with w.indent():
            w.line("return err")
        w.line(f"err = {check_decode_prim(f'u{width}', codec, name_prefix, 'check_buffer')}")
        w.line(f"if err != {names.config_fn('make_error_ok')}():")
        with w.indent():
            w.line("return err")
        w.line(f"correlation = {decode_prim('u16', codec, name_prefix, 'buffer')}")
        w.line(f"call_id = {decode_prim(f'u{width}', codec, name_prefix, 'buffer')}")
        w.line("")
        w.line("match call_id:")
        with w.indent():
            for leaf in proto.dispatch:
                w.line(f"case {format_enum_tag(ids[leaf.fqn], width)}:")
                with w.indent():
                    w.line(f"return self.{internal_receive(names, leaf, name_prefix)}(correlation, buffer)")
            w.line("case _:")
            with w.indent():
                w.line(f"return {names.config_fn('make_error_invalid_call_id')}()")
    w.line()
    return w.text()
