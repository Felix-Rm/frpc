from collections.abc import Callable
from dataclasses import dataclass

from frpc.codegen.backends.cpp.ns import cfg_sym, qualify_name
from frpc.codegen.backends.cpp.syms import (
    cfg_cview,
    cfg_view,
    enum_variant,
    error_incomplete,
    error_invalid_enum,
    error_invalid_variant,
    error_ok,
    error_type,
    fail_unless_ok,
    field_name,
    make_error,
    qualified_cpp_type,
    type_name,
)
from frpc.codegen.codec_names import method_name, prefixed_type_key
from frpc.codegen.writer import Writer
from frpc.config import CodeStyle
from frpc.ir.codec_plan import (
    AlternativeCodec,
    BytesCodec,
    CodecUsage,
    EnumCodec,
    FloatCodec,
    IntCodec,
    ListCodec,
    MapCodec,
    PrimCodec,
    SetCodec,
    SizeCodec,
    StructCodec,
    build_codec_plan,
    collect_codec_usage,
)
from frpc.ir.hashutil import format_enum_tag
from frpc.ir.model import Ir
from frpc.ir.typespec import MapType, SetType, TypeExpr


def _encode_call(expr: TypeExpr, value_expr: str, name_prefix: str) -> str:
    return f"encode_{prefixed_type_key(expr, name_prefix)}(out, {value_expr})"


def _check_encode_call(expr: TypeExpr, value_expr: str, name_prefix: str) -> str:
    return f"check_encode_{prefixed_type_key(expr, name_prefix)}(buf, out, {value_expr})"


def _decode_call(expr: TypeExpr, out_expr: str, name_prefix: str) -> str:
    return f"decode_{prefixed_type_key(expr, name_prefix)}(in, {out_expr})"


@dataclass(slots=True)
class CodecPrinter:
    decls: Writer
    impls: Writer
    classname: str
    started: bool = False

    def _group(self) -> None:
        if self.started:
            self.decls.line()
            self.impls.line()
        self.started = True

    def _decl(self, sig: str) -> None:
        self.decls.line(f"static constexpr {sig};")

    def _impl(self, sig: str, body: Callable[[Writer], None]) -> None:
        paren = sig.index("(")
        name_start = sig.rfind(" ", 0, paren) + 1
        qualified = f"{sig[:name_start]}{self.classname}::{sig[name_start:]}"
        with self.impls.block(f"constexpr {qualified} {{", "}"):
            body(self.impls)

    def add_pair(
        self,
        check_sig: str,
        check_body: Callable[[Writer], None],
        exec_sig: str,
        exec_body: Callable[[Writer], None],
    ) -> None:
        self._group()
        self._decl(check_sig)
        self._decl(exec_sig)
        self._impl(check_sig, check_body)
        self.impls.line()
        self._impl(exec_sig, exec_body)

    def add_decode(self, sig: str, body: Callable[[Writer], None]) -> None:
        self._group()
        self._decl(sig)
        self._impl(sig, body)


def emit_codec_class(
    ir: Ir,
    classname: str,
    config_ns: str,
    type_ns: str,
    style: CodeStyle,
    name_prefix: str,
    usage: CodecUsage | None = None,
) -> tuple[str, str]:
    if usage is None:
        usage = collect_codec_usage(ir)
    usage, codec_units = build_codec_plan(ir, usage)
    span = cfg_view(config_ns, style)
    cspan = cfg_cview(config_ns, style)
    buf_ty = cfg_sym("classes", "message_buffer_type", config_ns, style)
    err_ty = error_type(config_ns, style)
    ok = error_ok(config_ns, style)
    incomplete = error_incomplete(config_ns, style)
    bad_enum = error_invalid_enum(config_ns, style)
    bad_variant = error_invalid_variant(config_ns, style)
    decls = Writer.c_family()
    impls = Writer.c_family()
    decls.push()
    printer = CodecPrinter(decls, impls, classname)
    add_pair = printer.add_pair
    add_decode = printer.add_decode

    def enc(name: str) -> str:
        return method_name("encode", name, name_prefix)

    def check_enc(name: str) -> str:
        return method_name("check_encode", name, name_prefix)

    def dec(name: str) -> str:
        return method_name("decode", name, name_prefix)

    u8_t = cfg_sym("types", "u8_type", config_ns, style)
    size_t = cfg_sym("types", "size_type", config_ns, style)
    copy_bytes = cfg_sym("functions", "copy_bytes", config_ns, style)
    move_fn = cfg_sym("functions", "move", config_ns, style)

    def cfg_fn(name: str) -> str:
        return cfg_sym("functions", name, config_ns, style)

    for unit in codec_units:
        match unit:
            case PrimCodec(name="bool"):
                bool_t = cfg_sym("types", "bool_type", config_ns, style)

                def check_enc_bool(w: Writer) -> None:
                    w.line("(void)value;")
                    w.line(f"if (!ensure_view(buf, out, 1)) return {make_error('msg_too_long', config_ns, style)};")
                    w.line("out = out.subview(1);")
                    w.line(f"return {ok};")

                def enc_bool(w: Writer) -> None:
                    w.line("out[0] = value ? 1 : 0;")
                    w.line("out = out.subview(1);")

                def dec_bool(w: Writer) -> None:
                    w.line(f"if (in.size() < 1) return {incomplete};")
                    w.line("value = in[0] != 0;")
                    w.line("in = in.subview(1);")
                    w.line(f"return {ok};")

                add_pair(
                    f"{err_ty} {check_enc('bool')}({buf_ty}& buf, {span}& out, {bool_t} const& value)",
                    check_enc_bool,
                    f"void {enc('bool')}({span}& out, {bool_t} const& value)",
                    enc_bool,
                )
                add_decode(
                    f"{err_ty} {dec('bool')}({cspan}& in, {bool_t}& value)",
                    dec_bool,
                )

            case IntCodec(width=width, name=name, signed=signed):
                ty = cfg_sym("types", f"{name}_type", config_ns, style)
                uty = cfg_sym("types", f"u{width}_type", config_ns, style)
                nbytes = width // 8

                def check_enc_int(w: Writer, nbytes: int = nbytes) -> None:
                    w.line("(void)value;")
                    w.line(f"if (!ensure_view(buf, out, {nbytes})) return {make_error('msg_too_long', config_ns, style)};")
                    w.line(f"out = out.subview({nbytes});")
                    w.line(f"return {ok};")

                def enc_int(
                    w: Writer,
                    nbytes: int = nbytes,
                    signed: bool = signed,
                    uty: str = uty,
                ) -> None:
                    if signed:
                        w.line(f"{uty} const raw = static_cast<{uty}>(value);")
                    else:
                        w.line(f"{uty} const raw = value;")
                    for i in range(nbytes):
                        w.line(f"out[{i}] = static_cast<{u8_t}>((raw >> {8 * i}) & 0xffu);")
                    w.line(f"out = out.subview({nbytes});")

                def dec_int(
                    w: Writer,
                    nbytes: int = nbytes,
                    signed: bool = signed,
                    ty: str = ty,
                    uty: str = uty,
                ) -> None:
                    w.line(f"if (in.size() < {nbytes}) return {incomplete};")
                    w.line(f"{uty} raw = 0;")
                    for i in range(nbytes):
                        w.line(f"raw |= static_cast<{uty}>(in[{i}]) << {8 * i};")
                    w.line(f"in = in.subview({nbytes});")
                    if signed:
                        w.line(f"value = static_cast<{ty}>(raw);")
                    else:
                        w.line("value = raw;")
                    w.line(f"return {ok};")

                add_pair(
                    f"{err_ty} {check_enc(name)}({buf_ty}& buf, {span}& out, {ty} const& value)",
                    check_enc_int,
                    f"void {enc(name)}({span}& out, {ty} const& value)",
                    enc_int,
                )
                add_decode(
                    f"{err_ty} {dec(name)}({cspan}& in, {ty}& value)",
                    dec_int,
                )

            case FloatCodec(name=name, bits=bits):
                ty = cfg_sym("types", f"{name}_type", config_ns, style)
                uty = cfg_sym("types", f"u{bits}_type", config_ns, style)
                nbytes = bits // 8

                def check_enc_float(w: Writer, uty: str = uty, nbytes: int = nbytes, bits: int = bits) -> None:
                    w.line(f"{uty} raw{{}};")
                    w.line(f"{copy_bytes}(&raw, &value, {nbytes});")
                    w.line(f"return {check_enc(f'u{bits}')}(buf, out, raw);")

                def enc_float(w: Writer, uty: str = uty, nbytes: int = nbytes, bits: int = bits) -> None:
                    w.line(f"{uty} raw{{}};")
                    w.line(f"{copy_bytes}(&raw, &value, {nbytes});")
                    w.line(f"{enc(f'u{bits}')}(out, raw);")

                def dec_float(
                    w: Writer,
                    ty: str = ty,
                    uty: str = uty,
                    nbytes: int = nbytes,
                    bits: int = bits,
                ) -> None:
                    w.line(f"{uty} raw{{}};")
                    w.line(fail_unless_ok(f"{dec(f'u{bits}')}(in, raw)", ok))
                    w.line(f"{copy_bytes}(&value, &raw, {nbytes});")
                    w.line(f"return {ok};")

                add_pair(
                    f"{err_ty} {check_enc(name)}({buf_ty}& buf, {span}& out, {ty} const& value)",
                    check_enc_float,
                    f"void {enc(name)}({span}& out, {ty} const& value)",
                    enc_float,
                )
                add_decode(
                    f"{err_ty} {dec(name)}({cspan}& in, {ty}& value)",
                    dec_float,
                )

            case SizeCodec():

                def check_enc_size(w: Writer) -> None:
                    w.line(f"{size_t} need = 1;")
                    w.line(f"for ({size_t} v = value; v >= 0x80u; v >>= 7) ++need;")
                    w.line(f"if (!ensure_view(buf, out, need)) return {make_error('msg_too_long', config_ns, style)};")
                    w.line("out = out.subview(need);")
                    w.line(f"return {ok};")

                def enc_size(w: Writer) -> None:
                    with w.block("for (;;) {", "}"):
                        w.line(f"{u8_t} byte = static_cast<{u8_t}>(value & 0x7fu);")
                        w.line("value >>= 7;")
                        w.line(f"if (value != 0) byte = static_cast<{u8_t}>(byte | 0x80u);")
                        w.line("out[0] = byte;")
                        w.line("out = out.subview(1);")
                        w.line("if ((byte & 0x80u) == 0) return;")

                def dec_size(w: Writer) -> None:
                    w.line("value = 0;")
                    with w.block(
                        f"for ({u8_t} shift = 0; shift < sizeof({size_t}) * 8; shift += 7) {{",
                        "}",
                    ):
                        w.line(f"if (in.size() < 1) return {incomplete};")
                        w.line(f"{u8_t} byte = in[0];")
                        w.line("in = in.subview(1);")
                        w.line(f"value |= static_cast<{size_t}>(byte & 0x7fu) << shift;")
                        w.line(f"if ((byte & 0x80u) == 0) return {ok};")
                    w.line(f"return {incomplete};")

                add_pair(
                    f"{err_ty} {check_enc('size')}({buf_ty}& buf, {span}& out, {size_t} value)",
                    check_enc_size,
                    f"void {enc('size')}({span}& out, {size_t} value)",
                    enc_size,
                )
                add_decode(
                    f"{err_ty} {dec('size')}({cspan}& in, {size_t}& value)",
                    dec_size,
                )

            case BytesCodec(name="string"):
                string_t = cfg_sym("types", "string_type", config_ns, style)

                def check_enc_string(w: Writer) -> None:
                    w.line(fail_unless_ok(check_enc("size") + f"(buf, out, {cfg_fn('string_size')}(value))", ok))
                    w.line(f"if (!ensure_view(buf, out, {cfg_fn('string_size')}(value))) return {make_error('msg_too_long', config_ns, style)};")
                    w.line(f"out = out.subview({cfg_fn('string_size')}(value));")
                    w.line(f"return {ok};")

                def enc_string(w: Writer) -> None:
                    w.line(f"{enc('size')}(out, {cfg_fn('string_size')}(value));")
                    w.line(f"if ({cfg_fn('string_size')}(value) != 0) {copy_bytes}(out.data(), {cfg_fn('string_data')}(value), {cfg_fn('string_size')}(value));")
                    w.line(f"out = out.subview({cfg_fn('string_size')}(value));")

                def dec_string(w: Writer) -> None:
                    w.line(f"{size_t} size = 0;")
                    w.line(fail_unless_ok(f"{dec('size')}(in, size)", ok))
                    w.line(f"if (size > in.size()) return {incomplete};")
                    w.line(f"if (!{cfg_fn('string_resize')}(value, size)) return {make_error('msg_too_long', config_ns, style)};")
                    w.line(f"if (size != 0) {copy_bytes}({cfg_fn('string_data')}(value), in.data(), size);")
                    w.line("in = in.subview(size);")
                    w.line(f"return {ok};")

                add_pair(
                    f"{err_ty} {check_enc('string')}({buf_ty}& buf, {span}& out, {string_t} const& value)",
                    check_enc_string,
                    f"void {enc('string')}({span}& out, {string_t} const& value)",
                    enc_string,
                )
                add_decode(
                    f"{err_ty} {dec('string')}({cspan}& in, {string_t}& value)",
                    dec_string,
                )

            case BytesCodec(name="bytes"):
                bytes_t = cfg_sym("types", "bytes_type", config_ns, style)

                def check_enc_bytes(w: Writer) -> None:
                    w.line(fail_unless_ok(check_enc("size") + f"(buf, out, {cfg_fn('bytes_size')}(value))", ok))
                    w.line(f"if (!ensure_view(buf, out, {cfg_fn('bytes_size')}(value))) return {make_error('msg_too_long', config_ns, style)};")
                    w.line(f"out = out.subview({cfg_fn('bytes_size')}(value));")
                    w.line(f"return {ok};")

                def enc_bytes(w: Writer) -> None:
                    w.line(f"{enc('size')}(out, {cfg_fn('bytes_size')}(value));")
                    w.line(f"if ({cfg_fn('bytes_size')}(value) != 0) {copy_bytes}(out.data(), {cfg_fn('bytes_data')}(value), {cfg_fn('bytes_size')}(value));")
                    w.line(f"out = out.subview({cfg_fn('bytes_size')}(value));")

                def dec_bytes(w: Writer) -> None:
                    w.line(f"{size_t} size = 0;")
                    w.line(fail_unless_ok(f"{dec('size')}(in, size)", ok))
                    w.line(f"if (size > in.size()) return {incomplete};")
                    w.line(f"if (!{cfg_fn('bytes_resize')}(value, size)) return {make_error('msg_too_long', config_ns, style)};")
                    w.line(f"if (size != 0) {copy_bytes}({cfg_fn('bytes_data')}(value), in.data(), size);")
                    w.line("in = in.subview(size);")
                    w.line(f"return {ok};")

                add_pair(
                    f"{err_ty} {check_enc('bytes')}({buf_ty}& buf, {span}& out, {bytes_t} const& value)",
                    check_enc_bytes,
                    f"void {enc('bytes')}({span}& out, {bytes_t} const& value)",
                    enc_bytes,
                )
                add_decode(
                    f"{err_ty} {dec('bytes')}({cspan}& in, {bytes_t}& value)",
                    dec_bytes,
                )

            case ListCodec(expr=list_ty):
                suffix = prefixed_type_key(list_ty, name_prefix)
                elem = list_ty.element
                container_ty = qualified_cpp_type(list_ty, config_ns, type_ns, style)

                def check_enc_list(w: Writer, elem: TypeExpr = elem) -> None:
                    w.line(fail_unless_ok(check_enc("size") + f"(buf, out, {cfg_fn('list_size')}(value))", ok))
                    with w.block(
                        f"for (auto it = {cfg_fn('list_begin')}(value); {cfg_fn('list_iterator_ne')}(it, {cfg_fn('list_end')}(value)); it = {cfg_fn('list_iterator_next')}(it)) {{",
                        "}",
                    ):
                        w.line(fail_unless_ok(_check_encode_call(elem, f"{cfg_fn('list_iterator_value')}(it)", name_prefix), ok))
                    w.line(f"return {ok};")

                def enc_list(w: Writer, elem: TypeExpr = elem) -> None:
                    w.line(f"{enc('size')}(out, {cfg_fn('list_size')}(value));")
                    with w.block(
                        f"for (auto it = {cfg_fn('list_begin')}(value); {cfg_fn('list_iterator_ne')}(it, {cfg_fn('list_end')}(value)); it = {cfg_fn('list_iterator_next')}(it)) {{",
                        "}",
                    ):
                        item = f"{cfg_fn('list_iterator_value')}(it)"
                        w.line(f"{_encode_call(elem, item, name_prefix)};")

                def dec_list(w: Writer, elem: TypeExpr = elem) -> None:
                    elem_ty = qualified_cpp_type(elem, config_ns, type_ns, style)
                    w.line(f"{size_t} size = 0;")
                    w.line(fail_unless_ok(f"{dec('size')}(in, size)", ok))
                    w.line(f"{cfg_fn('list_clear')}(value);")
                    w.line(f"if (!{cfg_fn('list_reserve')}(value, size)) return {make_error('msg_too_long', config_ns, style)};")
                    with w.block(f"for ({size_t} i = 0; i < size; ++i) {{", "}"):
                        w.line(f"{elem_ty} item{{}};")
                        w.line(fail_unless_ok(_decode_call(elem, "item", name_prefix), ok))
                        w.line(f"{cfg_fn('list_push_back')}(value, {move_fn}(item));")
                    w.line(f"return {ok};")

                add_pair(
                    f"{err_ty} check_encode_{suffix}({buf_ty}& buf, {span}& out, {container_ty} const& value)",
                    check_enc_list,
                    f"void encode_{suffix}({span}& out, {container_ty} const& value)",
                    enc_list,
                )
                add_decode(
                    f"{err_ty} decode_{suffix}({cspan}& in, {container_ty}& value)",
                    dec_list,
                )

            case MapCodec(expr=map_ty):
                suffix = prefixed_type_key(map_ty, name_prefix)
                key_ty = qualified_cpp_type(map_ty.key, config_ns, type_ns, style)
                val_ty = qualified_cpp_type(map_ty.value, config_ns, type_ns, style)
                container_ty = qualified_cpp_type(map_ty, config_ns, type_ns, style)

                def check_enc_map(w: Writer, map_ty: MapType = map_ty) -> None:
                    w.line(fail_unless_ok(check_enc("size") + f"(buf, out, {cfg_fn('map_size')}(value))", ok))
                    with w.block(
                        f"for (auto it = {cfg_fn('map_begin')}(value); {cfg_fn('map_iterator_ne')}(it, {cfg_fn('map_end')}(value)); it = {cfg_fn('map_iterator_next')}(it)) {{",
                        "}",
                    ):
                        w.line(fail_unless_ok(_check_encode_call(map_ty.key, f"{cfg_fn('map_iterator_key')}(it)", name_prefix), ok))
                        w.line(fail_unless_ok(_check_encode_call(map_ty.value, f"{cfg_fn('map_iterator_value')}(it)", name_prefix), ok))
                    w.line(f"return {ok};")

                def enc_map(w: Writer, map_ty: MapType = map_ty) -> None:
                    w.line(f"{enc('size')}(out, {cfg_fn('map_size')}(value));")
                    with w.block(
                        f"for (auto it = {cfg_fn('map_begin')}(value); {cfg_fn('map_iterator_ne')}(it, {cfg_fn('map_end')}(value)); it = {cfg_fn('map_iterator_next')}(it)) {{",
                        "}",
                    ):
                        key = f"{cfg_fn('map_iterator_key')}(it)"
                        val = f"{cfg_fn('map_iterator_value')}(it)"
                        w.line(f"{_encode_call(map_ty.key, key, name_prefix)};")
                        w.line(f"{_encode_call(map_ty.value, val, name_prefix)};")

                def dec_map(
                    w: Writer,
                    map_ty: MapType = map_ty,
                    key_ty: str = key_ty,
                    val_ty: str = val_ty,
                ) -> None:
                    w.line(f"{size_t} size = 0;")
                    w.line(fail_unless_ok(f"{dec('size')}(in, size)", ok))
                    w.line(f"{cfg_fn('map_clear')}(value);")
                    with w.block(f"for ({size_t} i = 0; i < size; ++i) {{", "}"):
                        w.line(f"{key_ty} key{{}};")
                        w.line(f"{val_ty} val{{}};")
                        w.line(fail_unless_ok(_decode_call(map_ty.key, "key", name_prefix), ok))
                        w.line(fail_unless_ok(_decode_call(map_ty.value, "val", name_prefix), ok))
                        w.line(f"{cfg_fn('map_insert')}(value, {move_fn}(key), {move_fn}(val));")
                    w.line(f"return {ok};")

                add_pair(
                    f"{err_ty} check_encode_{suffix}({buf_ty}& buf, {span}& out, {container_ty} const& value)",
                    check_enc_map,
                    f"void encode_{suffix}({span}& out, {container_ty} const& value)",
                    enc_map,
                )
                add_decode(
                    f"{err_ty} decode_{suffix}({cspan}& in, {container_ty}& value)",
                    dec_map,
                )

            case SetCodec(expr=set_ty):
                suffix = prefixed_type_key(set_ty, name_prefix)
                elem = set_ty.element
                container_ty = qualified_cpp_type(set_ty, config_ns, type_ns, style)

                def check_enc_set(w: Writer, elem: TypeExpr = elem) -> None:
                    w.line(fail_unless_ok(check_enc("size") + f"(buf, out, {cfg_fn('set_size')}(value))", ok))
                    with w.block(
                        f"for (auto it = {cfg_fn('set_begin')}(value); {cfg_fn('set_iterator_ne')}(it, {cfg_fn('set_end')}(value)); it = {cfg_fn('set_iterator_next')}(it)) {{",
                        "}",
                    ):
                        w.line(fail_unless_ok(_check_encode_call(elem, f"{cfg_fn('set_iterator_value')}(it)", name_prefix), ok))
                    w.line(f"return {ok};")

                def enc_set(w: Writer, elem: TypeExpr = elem) -> None:
                    w.line(f"{enc('size')}(out, {cfg_fn('set_size')}(value));")
                    with w.block(
                        f"for (auto it = {cfg_fn('set_begin')}(value); {cfg_fn('set_iterator_ne')}(it, {cfg_fn('set_end')}(value)); it = {cfg_fn('set_iterator_next')}(it)) {{",
                        "}",
                    ):
                        item = f"{cfg_fn('set_iterator_value')}(it)"
                        w.line(f"{_encode_call(elem, item, name_prefix)};")

                def dec_set(w: Writer, elem: TypeExpr = elem) -> None:
                    elem_ty = qualified_cpp_type(elem, config_ns, type_ns, style)
                    w.line(f"{size_t} size = 0;")
                    w.line(fail_unless_ok(f"{dec('size')}(in, size)", ok))
                    w.line(f"{cfg_fn('set_clear')}(value);")
                    w.line(f"if (!{cfg_fn('set_reserve')}(value, size)) return {make_error('msg_too_long', config_ns, style)};")
                    with w.block(f"for ({size_t} i = 0; i < size; ++i) {{", "}"):
                        w.line(f"{elem_ty} item{{}};")
                        w.line(fail_unless_ok(_decode_call(elem, "item", name_prefix), ok))
                        w.line(f"{cfg_fn('set_insert')}(value, {move_fn}(item));")
                    w.line(f"return {ok};")

                add_pair(
                    f"{err_ty} check_encode_{suffix}({buf_ty}& buf, {span}& out, {container_ty} const& value)",
                    check_enc_set,
                    f"void encode_{suffix}({span}& out, {container_ty} const& value)",
                    enc_set,
                )
                add_decode(
                    f"{err_ty} decode_{suffix}({cspan}& in, {container_ty}& value)",
                    dec_set,
                )

            case StructCodec(name=name, fields=fields):
                cls = type_name(name, style)
                ty = qualify_name(type_ns, cls)

                def check_enc_struct(w: Writer, fields=fields) -> None:
                    for fname, ftype in fields:
                        field = f"value.{field_name(fname, style)}"
                        w.line(fail_unless_ok(_check_encode_call(ftype, field, name_prefix), ok))
                    w.line(f"return {ok};")

                def enc_struct(w: Writer, fields=fields) -> None:
                    for fname, ftype in fields:
                        field = f"value.{field_name(fname, style)}"
                        w.line(f"{_encode_call(ftype, field, name_prefix)};")

                def dec_struct(w: Writer, fields=fields) -> None:
                    for fname, ftype in fields:
                        field = f"value.{field_name(fname, style)}"
                        w.line(fail_unless_ok(_decode_call(ftype, field, name_prefix), ok))
                    w.line(f"return {ok};")

                add_pair(
                    f"{err_ty} {check_enc(name)}({buf_ty}& buf, {span}& out, {ty} const& value)",
                    check_enc_struct,
                    f"void {enc(name)}({span}& out, {ty} const& value)",
                    enc_struct,
                )
                add_decode(
                    f"{err_ty} {dec(name)}({cspan}& in, {ty}& value)",
                    dec_struct,
                )

            case EnumCodec(name=name, variants=variants, tag_width=width, tags=tags):
                cls = type_name(name, style)
                ty = qualify_name(type_ns, cls)
                tag_t = cfg_sym("types", f"u{width}_type", config_ns, style)
                enc_fn = enc(f"u{width}")
                check_enc_fn = check_enc(f"u{width}")
                dec_fn = dec(f"u{width}")

                def check_enc_enum(
                    w: Writer,
                    variants=variants,
                    tags=tags,
                    width=width,
                    ty: str = ty,
                    check_enc_fn: str = check_enc_fn,
                ) -> None:
                    with w.block("switch (value) {", "}"):
                        for variant, tag in zip(variants, tags, strict=True):
                            w.line(f"case {ty}::{enum_variant(variant, style)}:")
                            with w.indent():
                                w.line(f"return {check_enc_fn}(buf, out, {format_enum_tag(tag, width)});")
                        w.line("default:")
                        with w.indent():
                            w.line(f"return {bad_enum};")

                def enc_enum(
                    w: Writer,
                    variants=variants,
                    tags=tags,
                    width=width,
                    ty: str = ty,
                    enc_fn: str = enc_fn,
                ) -> None:
                    with w.block("switch (value) {", "}"):
                        for variant, tag in zip(variants, tags, strict=True):
                            w.line(f"case {ty}::{enum_variant(variant, style)}:")
                            with w.indent():
                                w.line(f"{enc_fn}(out, {format_enum_tag(tag, width)}); return;")
                        w.line("default:")
                        with w.indent():
                            w.line("break;")

                def dec_enum(
                    w: Writer,
                    variants=variants,
                    tags=tags,
                    width=width,
                    tag_t: str = tag_t,
                    ty: str = ty,
                    dec_fn: str = dec_fn,
                ) -> None:
                    w.line(f"{tag_t} raw = 0;")
                    w.line(fail_unless_ok(f"{dec_fn}(in, raw)", ok))
                    with w.block("switch (raw) {", "}"):
                        for variant, tag in zip(variants, tags, strict=True):
                            w.line(f"case {format_enum_tag(tag, width)}:")
                            with w.indent():
                                w.line(f"value = {ty}::{enum_variant(variant, style)};")
                                w.line(f"return {ok};")
                        w.line("default:")
                        with w.indent():
                            w.line(f"return {bad_enum};")

                add_pair(
                    f"{err_ty} {check_enc(name)}({buf_ty}& buf, {span}& out, {ty} const& value)",
                    check_enc_enum,
                    f"void {enc(name)}({span}& out, {ty} const& value)",
                    enc_enum,
                )
                add_decode(
                    f"{err_ty} {dec(name)}({cspan}& in, {ty}& value)",
                    dec_enum,
                )

            case AlternativeCodec(name=name, variants=variants, tag_width=width, tags=tags):
                cls = type_name(name, style)
                ty = qualify_name(type_ns, cls)
                tag_t = cfg_sym("types", f"u{width}_type", config_ns, style)
                enc_fn = enc(f"u{width}")
                check_enc_fn = check_enc(f"u{width}")
                dec_fn = dec(f"u{width}")

                def check_enc_alt(
                    w: Writer,
                    variants=variants,
                    tags=tags,
                    width=width,
                    check_enc_fn: str = check_enc_fn,
                ) -> None:
                    with w.block(f"switch ({cfg_fn('alternative_index')}(value)) {{", "}"):
                        for idx, ((_vname, vtype), tag) in enumerate(zip(variants, tags, strict=True)):
                            with w.block(f"case {idx}: {{", "}"):
                                w.line(
                                    fail_unless_ok(
                                        f"{check_enc_fn}(buf, out, {format_enum_tag(tag, width)})",
                                        ok,
                                    )
                                )
                                w.line(f"auto const& alt = {cfg_fn('alternative_value')}<{idx}>(value);")
                                w.line(f"return {_check_encode_call(vtype, 'alt', name_prefix)};")
                        w.line("default:")
                        with w.indent():
                            w.line(f"return {bad_variant};")

                def enc_alt(
                    w: Writer,
                    variants=variants,
                    tags=tags,
                    width=width,
                    enc_fn: str = enc_fn,
                ) -> None:
                    with w.block(f"switch ({cfg_fn('alternative_index')}(value)) {{", "}"):
                        for idx, ((_vname, vtype), tag) in enumerate(zip(variants, tags, strict=True)):
                            with w.block(f"case {idx}: {{", "}"):
                                w.line(f"{enc_fn}(out, {format_enum_tag(tag, width)});")
                                w.line(f"auto const& alt = {cfg_fn('alternative_value')}<{idx}>(value);")
                                w.line(f"{_encode_call(vtype, 'alt', name_prefix)};")
                                w.line("return;")
                        w.line("default:")
                        with w.indent():
                            w.line("break;")

                def dec_alt(
                    w: Writer,
                    variants=variants,
                    tags=tags,
                    width=width,
                    tag_t: str = tag_t,
                    dec_fn: str = dec_fn,
                ) -> None:
                    w.line(f"{tag_t} tag = 0;")
                    w.line(fail_unless_ok(f"{dec_fn}(in, tag)", ok))
                    with w.block("switch (tag) {", "}"):
                        for idx, ((_vname, vtype), tag) in enumerate(zip(variants, tags, strict=True)):
                            inner = qualified_cpp_type(vtype, config_ns, type_ns, style)
                            with w.block(f"case {format_enum_tag(tag, width)}: {{", "}"):
                                w.line(f"{inner} alt{{}};")
                                w.line(fail_unless_ok(_decode_call(vtype, "alt", name_prefix), ok))
                                w.line(f"value = {cfg_fn('make_alternative')}<{ty}>({idx}, {move_fn}(alt));")
                                w.line(f"return {ok};")
                        w.line("default:")
                        with w.indent():
                            w.line(f"return {bad_variant};")

                add_pair(
                    f"{err_ty} {check_enc(name)}({buf_ty}& buf, {span}& out, {ty} const& value)",
                    check_enc_alt,
                    f"void {enc(name)}({span}& out, {ty} const& value)",
                    enc_alt,
                )
                add_decode(
                    f"{err_ty} {dec(name)}({cspan}& in, {ty}& value)",
                    dec_alt,
                )

    bool_ty = cfg_sym("types", "bool_type", config_ns, style)
    header_w = Writer.c_family()
    header_w.line(f"class {classname} {{")
    header_w.line()
    header_w.line(" public:")
    header_w.line()
    header_w.include(decls.text().rstrip("\n"))
    header_w.line()
    header_w.line(" private:")
    header_w.line(f"  static constexpr {bool_ty} ensure_view({buf_ty}& buf, {span}& out, {size_t} need);")
    header_w.line("};")
    helper = Writer.c_family()
    with helper.block(f"constexpr {bool_ty} {classname}::ensure_view({buf_ty}& buf, {span}& out, {size_t} need) {{", "}"):
        with helper.block("if (out.size() >= need) {", "}"):
            helper.line("return true;")
        helper.line(f"{size_t} const offset = buf.size() - out.size();")
        with helper.block("if (!buf.reserve(offset + need) || !buf.resize(offset + need)) {", "}"):
            helper.line("return false;")
        helper.line("out = buf.view(offset, need);")
        helper.line("return true;")
    impl_text = helper.text().rstrip("\n")
    method_impls = impls.text().rstrip("\n")
    if method_impls:
        impl_text = f"{impl_text}\n\n{method_impls}"
    return header_w.text(), impl_text + ("\n" if impl_text else "")


def check_encode_expr(expr: TypeExpr, buf_var: str, out_var: str, value: str, codec_qual: str, name_prefix: str) -> str:
    qual = f"{codec_qual}::" if codec_qual else ""
    return f"{qual}check_encode_{prefixed_type_key(expr, name_prefix)}({buf_var}, {out_var}, {value})"


def encode_expr(expr: TypeExpr, out_var: str, value: str, codec_qual: str, name_prefix: str) -> str:
    qual = f"{codec_qual}::" if codec_qual else ""
    return f"{qual}encode_{prefixed_type_key(expr, name_prefix)}({out_var}, {value})"


def decode_expr(expr: TypeExpr, codec_qual: str, name_prefix: str, out_var: str, in_var: str = "in") -> str:
    qual = f"{codec_qual}::" if codec_qual else ""
    return f"{qual}decode_{prefixed_type_key(expr, name_prefix)}({in_var}, {out_var})"
