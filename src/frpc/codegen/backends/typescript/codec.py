from collections.abc import Callable
from dataclasses import dataclass

from frpc.codegen.backends.typescript.types import collect_ts_names, named_type_names, ts_type
from frpc.codegen.codec_names import method_name
from frpc.codegen.codec_names import prefixed_type_key as type_suffix
from frpc.codegen.names import Names
from frpc.codegen.writer import Writer
from frpc.config import CodeStyle
from frpc.ir.codec_plan import (
    AlternativeCodec,
    BytesCodec,
    CodecUnit,
    EnumCodec,
    FloatCodec,
    IntCodec,
    ListCodec,
    MapCodec,
    PrimCodec,
    SizeCodec,
    StructCodec,
    build_codec_plan,
)
from frpc.ir.hashutil import format_enum_tag
from frpc.ir.model import AlternativeDef, Ir
from frpc.ir.typespec import ListType, MapType, TypeExpr


@dataclass(slots=True)
class CodecPrinter:
    w: Writer
    names: Names
    classname: str
    prefix: str

    def enc(self, name: str) -> str:
        return method_name("encode", name, self.prefix)

    def check_enc(self, name: str) -> str:
        return method_name("check_encode", name, self.prefix)

    def dec(self, name: str) -> str:
        return method_name("decode", name, self.prefix)

    def check_dec(self, name: str) -> str:
        return method_name("check_decode", name, self.prefix)

    def add(self, sig: str, body: Callable[[], None]) -> None:
        self.w.line()
        with self.w.block(f"{sig} {{", "}"):
            body()

    def qcheck_enc(self, expr: TypeExpr, span: str, value: str) -> str:
        return f"{self.classname}.{self.check_enc(type_suffix(expr, self.prefix))}(buf, {span}, {value})"

    def qenc(self, expr: TypeExpr, span: str, value: str) -> str:
        return f"{self.classname}.{self.enc(type_suffix(expr, self.prefix))}({span}, {value})"

    def qcheck_dec(self, expr: TypeExpr, span: str) -> str:
        return f"{self.classname}.{self.check_dec(type_suffix(expr, self.prefix))}({span})"

    def qdec(self, expr: TypeExpr, span: str) -> str:
        return f"{self.classname}.{self.dec(type_suffix(expr, self.prefix))}({span})"

    def ensure(self, need: str) -> None:
        self.w.line(f"const grown = {self.classname}._ensure_view(buf, out, {need});")
        self.w.line("out = grown[1];")
        self.w.line(f"if (!grown[0]) return [{self.names.config_fn('make_error_msg_too_long')}(), out];")

    def buffer_view(self) -> str:
        return f"{self.names.config_class('message_buffer_type')}.{self.names.config_class('view_type')}"

    def check_enc_sig(self, name: str, value: str) -> str:
        return f"static {self.check_enc(name)}(buf: {self.names.config_class('message_buffer_type')}, out: {self.buffer_view()}, {value}): [{self.names.config_class('error_type')}, {self.buffer_view()}]"

    def enc_sig(self, name: str, value_ty: str) -> str:
        return f"static {self.enc(name)}(out: {self.buffer_view()}, value: {value_ty}): void"

    def check_dec_sig(self, name: str) -> str:
        return f"static {self.check_dec(name)}(inp: {self.buffer_view()}): {self.names.config_class('error_type')}"

    def dec_sig(self, name: str, ret: str, inp: str = "inp") -> str:
        return f"static {self.dec(name)}({inp}: {self.buffer_view()}): {ret}"

    def emit_unit(self, unit: CodecUnit) -> None:
        match unit:
            case PrimCodec(name="bool"):
                self.emit_bool()
            case IntCodec() as codec:
                self.emit_int(codec)
            case FloatCodec() as codec:
                self.emit_float(codec)
            case SizeCodec():
                self.emit_size()
            case BytesCodec(name=name):
                self.emit_bytes(name)
            case ListCodec(expr=list_ty):
                self.emit_list(list_ty)
            case MapCodec(expr=map_ty):
                self.emit_map(map_ty)
            case StructCodec() as codec:
                self.emit_struct(codec)
            case EnumCodec() as codec:
                self.emit_enum(codec)
            case AlternativeCodec() as codec:
                self.emit_alternative(codec)

    def emit_bool(self) -> None:
        def check_enc_bool() -> None:
            self.ensure("1")
            self.w.line("out.advance(1);")
            self.w.line(f"return [{self.names.config_fn('make_error_ok')}(), out];")

        def enc_bool() -> None:
            self.w.line("out.set(0, value ? 1 : 0);")
            self.w.line("out.advance(1);")

        def check_dec_bool() -> None:
            self.w.line(f"if (inp.size() < 1) return {self.names.config_fn('make_error_incomplete')}();")
            self.w.line("inp.advance(1);")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}();")

        def dec_bool() -> None:
            self.w.line("const value = inp.get(0) !== 0;")
            self.w.line("inp.advance(1);")
            self.w.line("return value;")

        self.add(self.check_enc_sig("bool", "_value: boolean"), check_enc_bool)
        self.add(self.enc_sig("bool", "boolean"), enc_bool)
        self.add(self.check_dec_sig("bool"), check_dec_bool)
        self.add(self.dec_sig("bool", "boolean"), dec_bool)

    def emit_int(self, codec: IntCodec) -> None:
        nbytes = codec.width // 8
        wide = codec.width == 64
        ty = "bigint" if wide else "number"

        def check_enc_int() -> None:
            self.ensure(str(nbytes))
            self.w.line(f"out.advance({nbytes});")
            self.w.line(f"return [{self.names.config_fn('make_error_ok')}(), out];")

        def enc_int() -> None:
            if wide:
                self.w.line(f"let raw = BigInt.asUintN({codec.width}, value);")
                for i in range(nbytes):
                    self.w.line(f"out.set({i}, Number(raw & 0xffn));")
                    if i + 1 < nbytes:
                        self.w.line("raw >>= 8n;")
            else:
                mask = (1 << codec.width) - 1
                self.w.line(f"const raw = value & 0x{mask:x};")
                for i in range(nbytes):
                    self.w.line(f"out.set({i}, (raw >> {8 * i}) & 0xff);")
            self.w.line(f"out.advance({nbytes});")

        def check_dec_int() -> None:
            self.w.line(f"if (inp.size() < {nbytes}) return {self.names.config_fn('make_error_incomplete')}();")
            self.w.line(f"inp.advance({nbytes});")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}();")

        def dec_int() -> None:
            if wide:
                self.w.line("let raw = 0n;")
                for i in range(nbytes):
                    self.w.line(f"raw |= BigInt(inp.get({i})) << {8 * i}n;")
                self.w.line(f"inp.advance({nbytes});")
                if codec.signed:
                    self.w.line(f"return BigInt.asIntN({codec.width}, raw);")
                else:
                    self.w.line("return raw;")
            else:
                self.w.line("let raw = 0;")
                for i in range(nbytes):
                    self.w.line(f"raw |= inp.get({i}) << {8 * i};")
                self.w.line(f"inp.advance({nbytes});")
                if codec.signed:
                    self.w.line(f"if (raw >= 0x{1 << (codec.width - 1):x}) raw -= 0x{1 << codec.width:x};")
                if not codec.signed and codec.width == 32:
                    self.w.line("return raw >>> 0;")
                else:
                    self.w.line("return raw;")

        self.add(self.check_enc_sig(codec.name, f"_value: {ty}"), check_enc_int)
        self.add(self.enc_sig(codec.name, ty), enc_int)
        self.add(self.check_dec_sig(codec.name), check_dec_int)
        self.add(self.dec_sig(codec.name, ty), dec_int)

    def emit_float(self, codec: FloatCodec) -> None:
        getter = "BigUint64" if codec.bits == 64 else "Uint32"

        def check_enc_float() -> None:
            self.w.line(f"const raw_buf = new ArrayBuffer({codec.bits // 8});")
            self.w.line(f"new DataView(raw_buf).setFloat{codec.bits}(0, value, true);")
            self.w.line(f"const raw = new DataView(raw_buf).get{getter}(0, true);")
            self.w.line(f"return {self.classname}.{self.check_enc(f'u{codec.bits}')}(buf, out, raw);")

        def enc_float() -> None:
            self.w.line(f"const raw_buf = new ArrayBuffer({codec.bits // 8});")
            self.w.line(f"new DataView(raw_buf).setFloat{codec.bits}(0, value, true);")
            self.w.line(f"const raw = new DataView(raw_buf).get{getter}(0, true);")
            self.w.line(f"{self.classname}.{self.enc(f'u{codec.bits}')}(out, raw);")

        def check_dec_float() -> None:
            self.w.line(f"return {self.classname}.{self.check_dec(f'u{codec.bits}')}(inp);")

        def dec_float() -> None:
            self.w.line(f"const raw = {self.classname}.{self.dec(f'u{codec.bits}')}(inp);")
            self.w.line(f"const raw_buf = new ArrayBuffer({codec.bits // 8});")
            self.w.line(f"new DataView(raw_buf).set{getter}(0, raw, true);")
            self.w.line(f"return new DataView(raw_buf).getFloat{codec.bits}(0, true);")

        self.add(self.check_enc_sig(codec.name, "value: number"), check_enc_float)
        self.add(self.enc_sig(codec.name, "number"), enc_float)
        self.add(self.check_dec_sig(codec.name), check_dec_float)
        self.add(self.dec_sig(codec.name, "number"), dec_float)

    def emit_size(self) -> None:
        def check_enc_size() -> None:
            self.w.line("let need = 1;")
            self.w.line("let v = value;")
            with self.w.block("while (v >= 0x80) {", "}"):
                self.w.line("need += 1;")
                self.w.line("v >>= 7;")
            self.ensure("need")
            self.w.line("out.advance(need);")
            self.w.line(f"return [{self.names.config_fn('make_error_ok')}(), out];")

        def enc_size() -> None:
            with self.w.block("for (;;) {", "}"):
                self.w.line("let byte = value & 0x7f;")
                self.w.line("value >>= 7;")
                self.w.line("if (value !== 0) byte |= 0x80;")
                self.w.line("out.set(0, byte);")
                self.w.line("out.advance(1);")
                self.w.line("if ((byte & 0x80) === 0) return;")

        def check_dec_size() -> None:
            with self.w.block("for (let shift = 0; shift < 64; shift += 7) {", "}"):
                self.w.line(f"if (inp.size() < 1) return {self.names.config_fn('make_error_incomplete')}();")
                self.w.line("const byte = inp.get(0);")
                self.w.line("inp.advance(1);")
                self.w.line(f"if ((byte & 0x80) === 0) return {self.names.config_fn('make_error_ok')}();")
            self.w.line(f"return {self.names.config_fn('make_error_incomplete')}();")

        def dec_size() -> None:
            self.w.line("let value = 0;")
            with self.w.block("for (let shift = 0; shift < 64; shift += 7) {", "}"):
                self.w.line("const byte = inp.get(0);")
                self.w.line("inp.advance(1);")
                self.w.line("value |= (byte & 0x7f) << shift;")
                self.w.line("if ((byte & 0x80) === 0) return value;")
            self.w.line("return value;")

        self.add(self.check_enc_sig("size", "value: number"), check_enc_size)
        self.add(self.enc_sig("size", "number"), enc_size)
        self.add(self.check_dec_sig("size"), check_dec_size)
        self.add(self.dec_sig("size", "number"), dec_size)

    def emit_bytes(self, name: str) -> None:
        value_ty = self.names.config_type(f"{name}_type")

        def check_enc_bytes() -> None:
            self.w.line(f"const sized = {self.classname}.{self.check_enc('size')}(buf, out, value.size());")
            self.w.line("out = sized[1];")
            self.w.line(f"if (sized[0] !== {self.names.config_fn('make_error_ok')}()) return sized;")
            self.ensure("value.size()")
            self.w.line("out.advance(value.size());")
            self.w.line(f"return [{self.names.config_fn('make_error_ok')}(), out];")

        def enc_bytes() -> None:
            self.w.line(f"{self.classname}.{self.enc('size')}(out, value.size());")
            with self.w.block("for (let i = 0; i < value.size(); ++i) {", "}"):
                self.w.line("out.set(i, value.data()[i]);")
            self.w.line("out.advance(value.size());")

        def check_dec_bytes() -> None:
            self.w.line("const probe = inp.subview(0);")
            self.w.line(f"const err = {self.classname}.{self.check_dec('size')}(probe);")
            self.w.line(f"if (err !== {self.names.config_fn('make_error_ok')}()) return err;")
            self.w.line(f"const size = {self.classname}.{self.dec('size')}(inp);")
            self.w.line(f"if (size > inp.size()) return {self.names.config_fn('make_error_incomplete')}();")
            self.w.line("inp.advance(size);")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}();")

        def dec_bytes() -> None:
            self.w.line(f"const size = {self.classname}.{self.dec('size')}(inp);")
            self.w.line(f"const value = new {value_ty}();")
            self.w.line("if (!value.resize(size)) return value;")
            with self.w.block("for (let i = 0; i < size; ++i) {", "}"):
                self.w.line("value.data()[i] = inp.get(i);")
            self.w.line("inp.advance(size);")
            self.w.line("return value;")

        self.add(self.check_enc_sig(name, f"value: {value_ty}"), check_enc_bytes)
        self.add(self.enc_sig(name, value_ty), enc_bytes)
        self.add(self.check_dec_sig(name), check_dec_bytes)
        self.add(self.dec_sig(name, value_ty), dec_bytes)

    def emit_list(self, list_ty: ListType) -> None:
        suffix = type_suffix(list_ty, self.prefix)
        elem = list_ty.element
        ty = ts_type(self.names, list_ty)

        def check_enc_list() -> None:
            self.w.line(f"let checked = {self.classname}.{self.check_enc('size')}(buf, out, value.size());")
            self.w.line("out = checked[1];")
            self.w.line(f"if (checked[0] !== {self.names.config_fn('make_error_ok')}()) return checked;")
            with self.w.block("for (const item of value) {", "}"):
                self.w.line(f"checked = {self.qcheck_enc(elem, 'out', 'item')};")
                self.w.line("out = checked[1];")
                self.w.line(f"if (checked[0] !== {self.names.config_fn('make_error_ok')}()) return checked;")
            self.w.line(f"return [{self.names.config_fn('make_error_ok')}(), out];")

        def enc_list() -> None:
            self.w.line(f"{self.classname}.{self.enc('size')}(out, value.size());")
            with self.w.block("for (const item of value) {", "}"):
                self.w.line(f"{self.qenc(elem, 'out', 'item')};")

        def check_dec_list() -> None:
            self.w.line("const probe = inp.subview(0);")
            self.w.line(f"let err = {self.classname}.{self.check_dec('size')}(probe);")
            self.w.line(f"if (err !== {self.names.config_fn('make_error_ok')}()) return err;")
            self.w.line(f"const size = {self.classname}.{self.dec('size')}(inp);")
            with self.w.block("for (let i = 0; i < size; ++i) {", "}"):
                self.w.line(f"err = {self.qcheck_dec(elem, 'inp')};")
                self.w.line(f"if (err !== {self.names.config_fn('make_error_ok')}()) return err;")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}();")

        def dec_list() -> None:
            self.w.line(f"const size = {self.classname}.{self.dec('size')}(inp);")
            self.w.line(f"const value: {ty} = new {self.names.config_type('list_type')}();")
            self.w.line("value.clear();")
            self.w.line("if (!value.reserve(size)) return value;")
            with self.w.block("for (let i = 0; i < size; ++i) {", "}"):
                self.w.line(f"value.push_back({self.qdec(elem, 'inp')});")
            self.w.line("return value;")

        self.add(self.check_enc_sig(suffix, f"value: {ty}"), check_enc_list)
        self.add(self.enc_sig(suffix, ty), enc_list)
        self.add(self.check_dec_sig(suffix), check_dec_list)
        self.add(self.dec_sig(suffix, ty), dec_list)

    def emit_map(self, map_ty: MapType) -> None:
        suffix = type_suffix(map_ty, self.prefix)
        ty = ts_type(self.names, map_ty)

        def check_enc_map() -> None:
            self.w.line(f"let checked = {self.classname}.{self.check_enc('size')}(buf, out, value.size());")
            self.w.line("out = checked[1];")
            self.w.line(f"if (checked[0] !== {self.names.config_fn('make_error_ok')}()) return checked;")
            with self.w.block("for (const entry of value) {", "}"):
                self.w.line(f"checked = {self.qcheck_enc(map_ty.key, 'out', 'entry.key()')};")
                self.w.line("out = checked[1];")
                self.w.line(f"if (checked[0] !== {self.names.config_fn('make_error_ok')}()) return checked;")
                self.w.line(f"checked = {self.qcheck_enc(map_ty.value, 'out', 'entry.value()')};")
                self.w.line("out = checked[1];")
                self.w.line(f"if (checked[0] !== {self.names.config_fn('make_error_ok')}()) return checked;")
            self.w.line(f"return [{self.names.config_fn('make_error_ok')}(), out];")

        def enc_map() -> None:
            self.w.line(f"{self.classname}.{self.enc('size')}(out, value.size());")
            with self.w.block("for (const entry of value) {", "}"):
                self.w.line(f"{self.qenc(map_ty.key, 'out', 'entry.key()')};")
                self.w.line(f"{self.qenc(map_ty.value, 'out', 'entry.value()')};")

        def check_dec_map() -> None:
            self.w.line("const probe = inp.subview(0);")
            self.w.line(f"let err = {self.classname}.{self.check_dec('size')}(probe);")
            self.w.line(f"if (err !== {self.names.config_fn('make_error_ok')}()) return err;")
            self.w.line(f"const size = {self.classname}.{self.dec('size')}(inp);")
            with self.w.block("for (let i = 0; i < size; ++i) {", "}"):
                self.w.line(f"err = {self.qcheck_dec(map_ty.key, 'inp')};")
                self.w.line(f"if (err !== {self.names.config_fn('make_error_ok')}()) return err;")
                self.w.line(f"err = {self.qcheck_dec(map_ty.value, 'inp')};")
                self.w.line(f"if (err !== {self.names.config_fn('make_error_ok')}()) return err;")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}();")

        def dec_map() -> None:
            self.w.line(f"const size = {self.classname}.{self.dec('size')}(inp);")
            self.w.line(f"const value: {ty} = new {self.names.config_type('map_type')}();")
            self.w.line("value.clear();")
            with self.w.block("for (let i = 0; i < size; ++i) {", "}"):
                self.w.line(f"const key = {self.qdec(map_ty.key, 'inp')};")
                self.w.line(f"const val = {self.qdec(map_ty.value, 'inp')};")
                self.w.line("value.insert(key, val);")
            self.w.line("return value;")

        self.add(self.check_enc_sig(suffix, f"value: {ty}"), check_enc_map)
        self.add(self.enc_sig(suffix, ty), enc_map)
        self.add(self.check_dec_sig(suffix), check_dec_map)
        self.add(self.dec_sig(suffix, ty), dec_map)

    def emit_struct(self, codec: StructCodec) -> None:
        cls = self.names.named_type(codec.name)
        fields = codec.fields

        def check_enc_struct() -> None:
            if not fields:
                self.w.line(f"return [{self.names.config_fn('make_error_ok')}(), out];")
                return
            for fname, ftype in fields:
                with self.w.block("{", "}"):
                    self.w.line(f"const checked = {self.qcheck_enc(ftype, 'out', f'value.{self.names.field(fname)}')};")
                    self.w.line("out = checked[1];")
                    self.w.line(f"if (checked[0] !== {self.names.config_fn('make_error_ok')}()) return checked;")
            self.w.line(f"return [{self.names.config_fn('make_error_ok')}(), out];")

        def enc_struct() -> None:
            for fname, ftype in fields:
                self.w.line(f"{self.qenc(ftype, 'out', f'value.{self.names.field(fname)}')};")

        def check_dec_struct() -> None:
            if not fields:
                self.w.line(f"return {self.names.config_fn('make_error_ok')}();")
                return
            for _fname, ftype in fields:
                with self.w.block("{", "}"):
                    self.w.line(f"const err = {self.qcheck_dec(ftype, 'inp')};")
                    self.w.line(f"if (err !== {self.names.config_fn('make_error_ok')}()) return err;")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}();")

        def dec_struct() -> None:
            if not fields:
                self.w.line(f"return new {cls}();")
                return
            args = ", ".join(self.qdec(ftype, "inp") for _, ftype in fields)
            self.w.line(f"return new {cls}({args});")

        self.add(self.check_enc_sig(codec.name, f"value: {cls}"), check_enc_struct)
        self.add(self.enc_sig(codec.name, cls), enc_struct)
        self.add(self.check_dec_sig(codec.name), check_dec_struct)
        self.add(self.dec_sig(codec.name, cls, "_inp" if not fields else "inp"), dec_struct)

    def emit_enum(self, codec: EnumCodec) -> None:
        cls = self.names.named_type(codec.name)
        width = codec.tag_width

        def check_enc_enum() -> None:
            with self.w.block("switch (value) {", "}"):
                for variant, tag in zip(codec.variants, codec.tags, strict=True):
                    self.w.line(f"case {cls}.{self.names.enum_variant(variant)}:")
                    with self.w.indent():
                        self.w.line(f"return {self.classname}.{self.check_enc(f'u{width}')}(buf, out, {format_enum_tag(tag, width)});")
                self.w.line("default:")
                with self.w.indent():
                    self.w.line(f"return [{self.names.config_fn('make_error_invalid_enum')}(), out];")

        def enc_enum() -> None:
            self.w.line(f"{self.classname}.{self.enc(f'u{width}')}(out, value);")

        def check_dec_enum() -> None:
            self.w.line("const probe = inp.subview(0);")
            self.w.line(f"const err = {self.classname}.{self.check_dec(f'u{width}')}(probe);")
            self.w.line(f"if (err !== {self.names.config_fn('make_error_ok')}()) return err;")
            self.w.line(f"const raw = {self.classname}.{self.dec(f'u{width}')}(inp);")
            with self.w.block("switch (raw) {", "}"):
                for tag in codec.tags:
                    self.w.line(f"case {format_enum_tag(tag, width)}:")
                    with self.w.indent():
                        self.w.line("break;")
                self.w.line("default:")
                with self.w.indent():
                    self.w.line(f"return {self.names.config_fn('make_error_invalid_enum')}();")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}();")

        def dec_enum() -> None:
            self.w.line(f"const raw = {self.classname}.{self.dec(f'u{width}')}(inp);")
            with self.w.block("switch (raw) {", "}"):
                for variant, tag in zip(codec.variants, codec.tags, strict=True):
                    self.w.line(f"case {format_enum_tag(tag, width)}:")
                    with self.w.indent():
                        self.w.line(f"return {cls}.{self.names.enum_variant(variant)};")
                self.w.line("default:")
                with self.w.indent():
                    self.w.line(f"return {cls}.{self.names.enum_variant(codec.variants[0])};")

        self.add(self.check_enc_sig(codec.name, f"value: {cls}"), check_enc_enum)
        self.add(self.enc_sig(codec.name, cls), enc_enum)
        self.add(self.check_dec_sig(codec.name), check_dec_enum)
        self.add(self.dec_sig(codec.name, cls), dec_enum)

    def emit_alternative(self, codec: AlternativeCodec) -> None:
        cls = self.names.named_type(codec.name)
        width = codec.tag_width
        variants = codec.variants
        tags = codec.tags

        def check_enc_alt() -> None:
            with self.w.block("switch (value.index()) {", "}"):
                for idx, ((_vname, vtype), tag) in enumerate(zip(variants, tags, strict=True)):
                    with self.w.block(f"case {idx}: {{", "}"):
                        self.w.line(f"const checked = {self.classname}.{self.check_enc(f'u{width}')}(buf, out, {format_enum_tag(tag, width)});")
                        self.w.line("out = checked[1];")
                        self.w.line(f"if (checked[0] !== {self.names.config_fn('make_error_ok')}()) return checked;")
                        self.w.line(f"return {self.qcheck_enc(vtype, 'out', f'value.value({idx}) as {ts_type(self.names, vtype)}')};")
                self.w.line("default:")
                with self.w.indent():
                    self.w.line(f"return [{self.names.config_fn('make_error_invalid_variant')}(), out];")

        def enc_alt() -> None:
            with self.w.block("switch (value.index()) {", "}"):
                for idx, ((_vname, vtype), tag) in enumerate(zip(variants, tags, strict=True)):
                    with self.w.block(f"case {idx}: {{", "}"):
                        self.w.line(f"{self.classname}.{self.enc(f'u{width}')}(out, {format_enum_tag(tag, width)});")
                        self.w.line(f"{self.qenc(vtype, 'out', f'value.value({idx}) as {ts_type(self.names, vtype)}')};")
                        self.w.line("return;")

        def check_dec_alt() -> None:
            self.w.line("const probe = inp.subview(0);")
            self.w.line(f"let err = {self.classname}.{self.check_dec(f'u{width}')}(probe);")
            self.w.line(f"if (err !== {self.names.config_fn('make_error_ok')}()) return err;")
            self.w.line(f"const tag = {self.classname}.{self.dec(f'u{width}')}(inp);")
            with self.w.block("switch (tag) {", "}"):
                for (_vname, vtype), tag in zip(variants, tags, strict=True):
                    self.w.line(f"case {format_enum_tag(tag, width)}:")
                    with self.w.indent():
                        self.w.line(f"return {self.qcheck_dec(vtype, 'inp')};")
                self.w.line("default:")
                with self.w.indent():
                    self.w.line(f"return {self.names.config_fn('make_error_invalid_variant')}();")

        def dec_alt() -> None:
            self.w.line(f"const tag = {self.classname}.{self.dec(f'u{width}')}(inp);")
            with self.w.block("switch (tag) {", "}"):
                for idx, ((_vname, vtype), tag) in enumerate(zip(variants, tags, strict=True)):
                    self.w.line(f"case {format_enum_tag(tag, width)}:")
                    with self.w.indent():
                        self.w.line(f"return new {self.names.config_type('alternative_type')}({idx}, {self.qdec(vtype, 'inp')});")
                self.w.line("default:")
                with self.w.indent():
                    self.w.line(f"return new {self.names.config_type('alternative_type')}(0, {self.qdec(variants[0][1], 'inp')});")

        self.add(self.check_enc_sig(codec.name, f"value: {cls}"), check_enc_alt)
        self.add(self.enc_sig(codec.name, cls), enc_alt)
        self.add(self.check_dec_sig(codec.name), check_dec_alt)
        self.add(self.dec_sig(codec.name, cls), dec_alt)


def _codec_config_imports(names: Names, ir: Ir, usage_primitives: set[str], usage_lists: set[ListType], usage_maps: set[MapType], usage_named: set[str]) -> list[str]:
    config_names = [f"{names.config_class('error_type')}", f"{names.config_class('message_buffer_type')}"]
    if "string" in usage_primitives:
        config_names.append(f"{names.config_type('string_type')}")
    if "bytes" in usage_primitives:
        config_names.append(f"{names.config_type('bytes_type')}")
    if usage_lists:
        config_names.append(f"{names.config_type('list_type')}")
    if usage_maps:
        config_names.append(f"{names.config_type('map_type')}")
    if any(isinstance(ir.schema.data_types[name], AlternativeDef) for name in usage_named):
        config_names.append(f"{names.config_type('alternative_type')}")
    config_names.extend(
        [
            f"{names.config_fn('make_error_incomplete')}",
            f"{names.config_fn('make_error_invalid_enum')}",
            f"{names.config_fn('make_error_invalid_variant')}",
            f"{names.config_fn('make_error_msg_too_long')}",
            f"{names.config_fn('make_error_ok')}",
        ]
    )
    return config_names


def emit_codec(
    ir: Ir,
    *,
    classname: str,
    config_import: str,
    types_import: str,
    name_prefix: str,
    style: CodeStyle,
) -> str:
    names = Names(style)
    usage, codec_units = build_codec_plan(ir)
    w = Writer.c_family()
    w.line("// DO NOT EDIT - frpc generated file")
    w.line()
    w.line(f"import {{ {', '.join(_codec_config_imports(names, ir, usage.primitives, usage.lists, usage.maps, usage.named))} }} from '{config_import}';")
    builtins: set[str] = set()
    containers: set[str] = set()
    named: set[str] = set()
    for list_ty in usage.lists:
        collect_ts_names(names, list_ty, builtins, containers, named)
    for map_ty in usage.maps:
        collect_ts_names(names, map_ty, builtins, containers, named)
    type_names = named_type_names(names, ir) + sorted(builtins)
    if type_names:
        w.line(f"import {{ {', '.join(type_names)} }} from '{types_import}';")
    w.line()
    w.line(f"export class {classname} {{")
    w.push()
    with w.block(
        f"private static _ensure_view(buf: {names.config_class('message_buffer_type')}, out: {names.config_class('message_buffer_type')}.{names.config_class('view_type')}, need: number): [boolean, {names.config_class('message_buffer_type')}.{names.config_class('view_type')}] {{",
        "}",
    ):
        w.line("if (out.size() >= need) return [true, out];")
        w.line("const offset = buf.size() - out.size();")
        w.line("if (!buf.reserve(offset + need) || !buf.resize(offset + need)) return [false, out];")
        w.line("return [true, buf.view(offset, need)];")

    printer = CodecPrinter(w, names, classname, name_prefix)
    for unit in codec_units:
        printer.emit_unit(unit)

    w.pop()
    w.line("}")
    w.line()
    return w.text()
