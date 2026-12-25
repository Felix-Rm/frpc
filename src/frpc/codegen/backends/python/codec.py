from collections.abc import Callable
from dataclasses import dataclass

from frpc.codegen.backends.python.types import collect_py_names, named_type_names, py_type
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
    SetCodec,
    SizeCodec,
    StructCodec,
    build_codec_plan,
)
from frpc.ir.hashutil import format_enum_tag
from frpc.ir.model import AlternativeDef, Ir
from frpc.ir.typespec import ListType, MapType, SetType, TypeExpr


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
        self.w.line("@staticmethod")
        self.w.line(sig)
        with self.w.indent():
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
        self.w.line(f"grown, out = {self.classname}._ensure_view(buf, out, {need})")
        self.w.line("if not grown:")
        with self.w.indent():
            self.w.line(f"return {self.names.config_fn('make_error_msg_too_long')}(), out")

    def buffer_view(self) -> str:
        return f"{self.names.config_class('message_buffer_type')}.{self.names.config_class('view_type')}"

    def check_enc_sig(self, name: str, value_ty: str) -> str:
        return f"def {self.check_enc(name)}(buf: {self.names.config_class('message_buffer_type')}, out: {self.buffer_view()}, value: {value_ty}) -> tuple[{self.names.config_class('error_type')}, {self.buffer_view()}]:"

    def enc_sig(self, name: str, value_ty: str) -> str:
        return f"def {self.enc(name)}(out: {self.buffer_view()}, value: {value_ty}) -> None:"

    def check_dec_sig(self, name: str) -> str:
        return f"def {self.check_dec(name)}(inp: {self.buffer_view()}) -> {self.names.config_class('error_type')}:"

    def dec_sig(self, name: str, ret: str) -> str:
        return f"def {self.dec(name)}(inp: {self.buffer_view()}) -> tuple[{ret}, {self.names.config_class('error_type')}]:"

    def ok(self) -> str:
        return f"{self.names.config_fn('make_error_ok')}()"

    def take_decoded(self, call: str, dest: str, fail: str) -> None:
        self.w.line(f"{dest}, err = {call}")
        self.w.line(f"if err != {self.ok()}:")
        with self.w.indent():
            self.w.line(f"return {fail}, err")

    def take_decoded_check(self, call: str, dest: str) -> None:
        self.w.line(f"{dest}, err = {call}")
        self.w.line(f"if err != {self.ok()}:")
        with self.w.indent():
            self.w.line("return err")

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
            case SetCodec(expr=set_ty):
                self.emit_set(set_ty)
            case StructCodec() as codec:
                self.emit_struct(codec)
            case EnumCodec() as codec:
                self.emit_enum(codec)
            case AlternativeCodec() as codec:
                self.emit_alternative(codec)

    def emit_bool(self) -> None:
        def check_enc_bool() -> None:
            self.w.line("del value")
            self.ensure("1")
            self.w.line("out.advance(1)")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}(), out")

        def enc_bool() -> None:
            self.w.line("out[0] = 1 if value else 0")
            self.w.line("out.advance(1)")

        def check_dec_bool() -> None:
            self.w.line("if len(inp) < 1:")
            with self.w.indent():
                self.w.line(f"return {self.names.config_fn('make_error_incomplete')}()")
            self.w.line("inp.advance(1)")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}()")

        def dec_bool() -> None:
            self.w.line("value = inp[0] != 0")
            self.w.line("inp.advance(1)")
            self.w.line(f"return value, {self.ok()}")

        self.add(self.check_enc_sig("bool", "bool"), check_enc_bool)
        self.add(self.enc_sig("bool", "bool"), enc_bool)
        self.add(self.check_dec_sig("bool"), check_dec_bool)
        self.add(self.dec_sig("bool", "bool"), dec_bool)

    def emit_int(self, codec: IntCodec) -> None:
        nbytes = codec.width // 8
        mask = (1 << codec.width) - 1
        sign_bit = 1 << (codec.width - 1)
        modulus = 1 << codec.width

        def check_enc_int() -> None:
            self.w.line("del value")
            self.ensure(str(nbytes))
            self.w.line(f"out.advance({nbytes})")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}(), out")

        def enc_int() -> None:
            self.w.line(f"raw = value & 0x{mask:X}")
            for i in range(nbytes):
                self.w.line(f"out[{i}] = (raw >> {8 * i}) & 0xFF")
            self.w.line(f"out.advance({nbytes})")

        def check_dec_int() -> None:
            self.w.line(f"if len(inp) < {nbytes}:")
            with self.w.indent():
                self.w.line(f"return {self.names.config_fn('make_error_incomplete')}()")
            self.w.line(f"inp.advance({nbytes})")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}()")

        def dec_int() -> None:
            self.w.line("raw = 0")
            for i in range(nbytes):
                self.w.line(f"raw |= inp[{i}] << {8 * i}")
            self.w.line(f"inp.advance({nbytes})")
            if codec.signed:
                self.w.line(f"if raw >= 0x{sign_bit:X}:")
                with self.w.indent():
                    self.w.line(f"raw -= 0x{modulus:X}")
            self.w.line(f"return raw, {self.ok()}")

        self.add(self.check_enc_sig(codec.name, "int"), check_enc_int)
        self.add(self.enc_sig(codec.name, "int"), enc_int)
        self.add(self.check_dec_sig(codec.name), check_dec_int)
        self.add(self.dec_sig(codec.name, "int"), dec_int)

    def emit_float(self, codec: FloatCodec) -> None:
        fmt = "<f" if codec.name == "f32" else "<d"
        nbytes = codec.bits // 8

        def check_enc_float() -> None:
            self.w.line(f"raw = int.from_bytes(struct.pack('{fmt}', value), 'little')")
            self.w.line(f"return {self.classname}.{self.check_enc(f'u{codec.bits}')}(buf, out, raw)")

        def enc_float() -> None:
            self.w.line(f"raw = int.from_bytes(struct.pack('{fmt}', value), 'little')")
            self.w.line(f"{self.classname}.{self.enc(f'u{codec.bits}')}(out, raw)")

        def check_dec_float() -> None:
            self.w.line(f"return {self.classname}.{self.check_dec(f'u{codec.bits}')}(inp)")

        def dec_float() -> None:
            self.take_decoded(f"{self.classname}.{self.dec(f'u{codec.bits}')}(inp)", "raw", "0.0")
            self.w.line(f"return struct.unpack('{fmt}', raw.to_bytes({nbytes}, 'little'))[0], {self.ok()}")

        self.add(self.check_enc_sig(codec.name, "float"), check_enc_float)
        self.add(self.enc_sig(codec.name, "float"), enc_float)
        self.add(self.check_dec_sig(codec.name), check_dec_float)
        self.add(self.dec_sig(codec.name, "float"), dec_float)

    def emit_size(self) -> None:
        def check_enc_size() -> None:
            self.w.line("need = 1")
            self.w.line("v = value")
            self.w.line("while v >= 0x80:")
            with self.w.indent():
                self.w.line("need += 1")
                self.w.line("v >>= 7")
            self.ensure("need")
            self.w.line("out.advance(need)")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}(), out")

        def enc_size() -> None:
            self.w.line("while True:")
            with self.w.indent():
                self.w.line("byte = value & 0x7F")
                self.w.line("value >>= 7")
                self.w.line("if value != 0:")
                with self.w.indent():
                    self.w.line("byte |= 0x80")
                self.w.line("out[0] = byte")
                self.w.line("out.advance(1)")
                self.w.line("if (byte & 0x80) == 0:")
                with self.w.indent():
                    self.w.line("return")

        def check_dec_size() -> None:
            self.w.line("for _shift in range(0, 64, 7):")
            with self.w.indent():
                self.w.line("if len(inp) < 1:")
                with self.w.indent():
                    self.w.line(f"return {self.names.config_fn('make_error_incomplete')}()")
                self.w.line("byte = inp[0]")
                self.w.line("inp.advance(1)")
                self.w.line("if (byte & 0x80) == 0:")
                with self.w.indent():
                    self.w.line(f"return {self.names.config_fn('make_error_ok')}()")
            self.w.line(f"return {self.names.config_fn('make_error_incomplete')}()")

        def dec_size() -> None:
            self.w.line("value = 0")
            self.w.line("for shift in range(0, 64, 7):")
            with self.w.indent():
                self.w.line("byte = inp[0]")
                self.w.line("inp.advance(1)")
                self.w.line("value |= (byte & 0x7F) << shift")
                self.w.line("if (byte & 0x80) == 0:")
                with self.w.indent():
                    self.w.line(f"return value, {self.ok()}")
            self.w.line(f"return value, {self.ok()}")

        self.add(self.check_enc_sig("size", "int"), check_enc_size)
        self.add(self.enc_sig("size", "int"), enc_size)
        self.add(self.check_dec_sig("size"), check_dec_size)
        self.add(self.dec_sig("size", "int"), dec_size)

    def emit_bytes(self, name: str) -> None:
        value_ty = self.names.config_type(f"{name}_type")

        size_fn = self.names.config_fn(f"{name}_size")
        data_fn = self.names.config_fn(f"{name}_data")

        def check_enc_bytes() -> None:
            self.w.line(f"err, out = {self.classname}.{self.check_enc('size')}(buf, out, {size_fn}(value))")
            self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
            with self.w.indent():
                self.w.line("return err, out")
            self.ensure(f"{size_fn}(value)")
            self.w.line(f"out.advance({size_fn}(value))")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}(), out")

        def enc_bytes() -> None:
            self.w.line(f"size = {size_fn}(value)")
            self.w.line(f"{self.classname}.{self.enc('size')}(out, size)")
            self.w.line("if size:")
            with self.w.indent():
                self.w.line(f"out.data()[:size] = {data_fn}(value)")
            self.w.line("out.advance(size)")

        def check_dec_bytes() -> None:
            self.w.line("probe = inp.subview(0)")
            self.w.line(f"err = {self.classname}.{self.check_dec('size')}(probe)")
            self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
            with self.w.indent():
                self.w.line("return err")
            self.take_decoded_check(f"{self.classname}.{self.dec('size')}(inp)", "size")
            self.w.line("if size > len(inp):")
            with self.w.indent():
                self.w.line(f"return {self.names.config_fn('make_error_incomplete')}()")
            self.w.line("inp.advance(size)")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}()")

        def dec_bytes() -> None:
            fail = "''" if name == "string" else "b''"
            self.take_decoded(f"{self.classname}.{self.dec('size')}(inp)", "size", fail)
            self.w.line("payload = bytes(inp.data()[:size])")
            self.w.line("inp.advance(size)")
            if name == "string":
                self.w.line(f"return payload.decode('utf-8'), {self.ok()}")
            else:
                self.w.line(f"return payload, {self.ok()}")

        self.add(self.check_enc_sig(name, value_ty), check_enc_bytes)
        self.add(self.enc_sig(name, value_ty), enc_bytes)
        self.add(self.check_dec_sig(name), check_dec_bytes)
        self.add(self.dec_sig(name, value_ty), dec_bytes)

    def emit_list(self, list_ty: ListType) -> None:
        suffix = type_suffix(list_ty, self.prefix)
        elem = list_ty.element
        list_ann = py_type(self.names, list_ty)

        def check_enc_list() -> None:
            self.w.line(f"err, out = {self.classname}.{self.check_enc('size')}(buf, out, {self.names.config_fn('list_size')}(value))")
            self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
            with self.w.indent():
                self.w.line("return err, out")
            self.w.line(f"it = {self.names.config_fn('list_begin')}(value)")
            self.w.line(f"end = {self.names.config_fn('list_end')}(value)")
            self.w.line(f"while {self.names.config_fn('list_iterator_ne')}(it, end):")
            with self.w.indent():
                self.w.line(f"item = {self.names.config_fn('list_iterator_value')}(it)")
                self.w.line(f"err, out = {self.qcheck_enc(elem, 'out', 'item')}")
                self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                with self.w.indent():
                    self.w.line("return err, out")
                self.w.line(f"it = {self.names.config_fn('list_iterator_next')}(it)")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}(), out")

        def enc_list() -> None:
            self.w.line(f"{self.classname}.{self.enc('size')}(out, {self.names.config_fn('list_size')}(value))")
            self.w.line(f"it = {self.names.config_fn('list_begin')}(value)")
            self.w.line(f"end = {self.names.config_fn('list_end')}(value)")
            self.w.line(f"while {self.names.config_fn('list_iterator_ne')}(it, end):")
            with self.w.indent():
                self.w.line(self.qenc(elem, "out", f"{self.names.config_fn('list_iterator_value')}(it)"))
                self.w.line(f"it = {self.names.config_fn('list_iterator_next')}(it)")

        def check_dec_list() -> None:
            self.w.line("probe = inp.subview(0)")
            self.w.line(f"err = {self.classname}.{self.check_dec('size')}(probe)")
            self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
            with self.w.indent():
                self.w.line("return err")
            self.take_decoded_check(f"{self.classname}.{self.dec('size')}(inp)", "size")
            self.w.line("for _ in range(size):")
            with self.w.indent():
                self.w.line(f"err = {self.qcheck_dec(elem, 'inp')}")
                self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                with self.w.indent():
                    self.w.line("return err")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}()")

        def dec_list() -> None:
            self.take_decoded(f"{self.classname}.{self.dec('size')}(inp)", "size", f"{list_ann}()")
            self.w.line(f"value = {list_ann}()")
            self.w.line(f"{self.names.config_fn('list_clear')}(value)")
            self.w.line(f"if not {self.names.config_fn('list_reserve')}(value, size):")
            with self.w.indent():
                self.w.line(f"return value, {self.names.config_fn('make_error_msg_too_long')}()")
            self.w.line("for _ in range(size):")
            with self.w.indent():
                self.take_decoded(self.qdec(elem, "inp"), "item", "value")
                self.w.line(f"{self.names.config_fn('list_push_back')}(value, item)")
            self.w.line(f"return value, {self.ok()}")

        self.add(self.check_enc_sig(suffix, list_ann), check_enc_list)
        self.add(self.enc_sig(suffix, list_ann), enc_list)
        self.add(self.check_dec_sig(suffix), check_dec_list)
        self.add(self.dec_sig(suffix, list_ann), dec_list)

    def emit_map(self, map_ty: MapType) -> None:
        suffix = type_suffix(map_ty, self.prefix)
        map_ann = py_type(self.names, map_ty)

        def check_enc_map() -> None:
            self.w.line(f"err, out = {self.classname}.{self.check_enc('size')}(buf, out, {self.names.config_fn('map_size')}(value))")
            self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
            with self.w.indent():
                self.w.line("return err, out")
            self.w.line(f"it = {self.names.config_fn('map_begin')}(value)")
            self.w.line(f"end = {self.names.config_fn('map_end')}(value)")
            self.w.line(f"while {self.names.config_fn('map_iterator_ne')}(it, end):")
            with self.w.indent():
                self.w.line(f"err, out = {self.qcheck_enc(map_ty.key, 'out', self.names.config_fn('map_iterator_key') + '(it)')}")
                self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                with self.w.indent():
                    self.w.line("return err, out")
                self.w.line(f"err, out = {self.qcheck_enc(map_ty.value, 'out', self.names.config_fn('map_iterator_value') + '(it)')}")
                self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                with self.w.indent():
                    self.w.line("return err, out")
                self.w.line(f"it = {self.names.config_fn('map_iterator_next')}(it)")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}(), out")

        def enc_map() -> None:
            self.w.line(f"{self.classname}.{self.enc('size')}(out, {self.names.config_fn('map_size')}(value))")
            self.w.line(f"it = {self.names.config_fn('map_begin')}(value)")
            self.w.line(f"end = {self.names.config_fn('map_end')}(value)")
            self.w.line(f"while {self.names.config_fn('map_iterator_ne')}(it, end):")
            with self.w.indent():
                self.w.line(self.qenc(map_ty.key, "out", f"{self.names.config_fn('map_iterator_key')}(it)"))
                self.w.line(self.qenc(map_ty.value, "out", f"{self.names.config_fn('map_iterator_value')}(it)"))
                self.w.line(f"it = {self.names.config_fn('map_iterator_next')}(it)")

        def check_dec_map() -> None:
            self.w.line("probe = inp.subview(0)")
            self.w.line(f"err = {self.classname}.{self.check_dec('size')}(probe)")
            self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
            with self.w.indent():
                self.w.line("return err")
            self.take_decoded_check(f"{self.classname}.{self.dec('size')}(inp)", "size")
            self.w.line("for _ in range(size):")
            with self.w.indent():
                self.w.line(f"err = {self.qcheck_dec(map_ty.key, 'inp')}")
                self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                with self.w.indent():
                    self.w.line("return err")
                self.w.line(f"err = {self.qcheck_dec(map_ty.value, 'inp')}")
                self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                with self.w.indent():
                    self.w.line("return err")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}()")

        def dec_map() -> None:
            self.take_decoded(f"{self.classname}.{self.dec('size')}(inp)", "size", f"{map_ann}()")
            self.w.line(f"value = {map_ann}()")
            self.w.line(f"{self.names.config_fn('map_clear')}(value)")
            self.w.line("for _ in range(size):")
            with self.w.indent():
                self.take_decoded(self.qdec(map_ty.key, "inp"), "key", "value")
                self.take_decoded(self.qdec(map_ty.value, "inp"), "val", "value")
                self.w.line(f"{self.names.config_fn('map_insert')}(value, key, val)")
            self.w.line(f"return value, {self.ok()}")

        self.add(self.check_enc_sig(suffix, map_ann), check_enc_map)
        self.add(self.enc_sig(suffix, map_ann), enc_map)
        self.add(self.check_dec_sig(suffix), check_dec_map)
        self.add(self.dec_sig(suffix, map_ann), dec_map)

    def emit_set(self, set_ty: SetType) -> None:
        suffix = type_suffix(set_ty, self.prefix)
        elem = set_ty.element
        set_ann = py_type(self.names, set_ty)

        def check_enc_set() -> None:
            self.w.line(f"err, out = {self.classname}.{self.check_enc('size')}(buf, out, {self.names.config_fn('set_size')}(value))")
            self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
            with self.w.indent():
                self.w.line("return err, out")
            self.w.line(f"it = {self.names.config_fn('set_begin')}(value)")
            self.w.line(f"end = {self.names.config_fn('set_end')}(value)")
            self.w.line(f"while {self.names.config_fn('set_iterator_ne')}(it, end):")
            with self.w.indent():
                self.w.line(f"item = {self.names.config_fn('set_iterator_value')}(it)")
                self.w.line(f"err, out = {self.qcheck_enc(elem, 'out', 'item')}")
                self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                with self.w.indent():
                    self.w.line("return err, out")
                self.w.line(f"it = {self.names.config_fn('set_iterator_next')}(it)")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}(), out")

        def enc_set() -> None:
            self.w.line(f"{self.classname}.{self.enc('size')}(out, {self.names.config_fn('set_size')}(value))")
            self.w.line(f"it = {self.names.config_fn('set_begin')}(value)")
            self.w.line(f"end = {self.names.config_fn('set_end')}(value)")
            self.w.line(f"while {self.names.config_fn('set_iterator_ne')}(it, end):")
            with self.w.indent():
                self.w.line(self.qenc(elem, "out", f"{self.names.config_fn('set_iterator_value')}(it)"))
                self.w.line(f"it = {self.names.config_fn('set_iterator_next')}(it)")

        def check_dec_set() -> None:
            self.w.line("probe = inp.subview(0)")
            self.w.line(f"err = {self.classname}.{self.check_dec('size')}(probe)")
            self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
            with self.w.indent():
                self.w.line("return err")
            self.take_decoded_check(f"{self.classname}.{self.dec('size')}(inp)", "size")
            self.w.line("for _ in range(size):")
            with self.w.indent():
                self.w.line(f"err = {self.qcheck_dec(elem, 'inp')}")
                self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                with self.w.indent():
                    self.w.line("return err")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}()")

        def dec_set() -> None:
            self.take_decoded(f"{self.classname}.{self.dec('size')}(inp)", "size", f"{set_ann}()")
            self.w.line(f"value = {set_ann}()")
            self.w.line(f"{self.names.config_fn('set_clear')}(value)")
            self.w.line(f"if not {self.names.config_fn('set_reserve')}(value, size):")
            with self.w.indent():
                self.w.line(f"return value, {self.names.config_fn('make_error_msg_too_long')}()")
            self.w.line("for _ in range(size):")
            with self.w.indent():
                self.take_decoded(self.qdec(elem, "inp"), "item", "value")
                self.w.line(f"{self.names.config_fn('set_insert')}(value, item)")
            self.w.line(f"return value, {self.ok()}")

        self.add(self.check_enc_sig(suffix, set_ann), check_enc_set)
        self.add(self.enc_sig(suffix, set_ann), enc_set)
        self.add(self.check_dec_sig(suffix), check_dec_set)
        self.add(self.dec_sig(suffix, set_ann), dec_set)

    def emit_struct(self, codec: StructCodec) -> None:
        cls = self.names.named_type(codec.name)
        fields = codec.fields

        def check_enc_struct() -> None:
            if not fields:
                self.w.line("del buf, value")
                self.w.line(f"return {self.names.config_fn('make_error_ok')}(), out")
                return
            for fname, ftype in fields:
                self.w.line(f"err, out = {self.qcheck_enc(ftype, 'out', f'value.{self.names.field(fname)}')}")
                self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                with self.w.indent():
                    self.w.line("return err, out")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}(), out")

        def enc_struct() -> None:
            if not fields:
                self.w.line("del out, value")
                return
            for fname, ftype in fields:
                self.w.line(self.qenc(ftype, "out", f"value.{self.names.field(fname)}"))

        def check_dec_struct() -> None:
            if not fields:
                self.w.line("del inp")
                self.w.line(f"return {self.names.config_fn('make_error_ok')}()")
                return
            for _fname, ftype in fields:
                self.w.line(f"err = {self.qcheck_dec(ftype, 'inp')}")
                self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                with self.w.indent():
                    self.w.line("return err")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}()")

        def dec_struct() -> None:
            if not fields:
                self.w.line("del inp")
                self.w.line(f"return {cls}(), {self.ok()}")
                return
            for fname, ftype in fields:
                self.take_decoded(self.qdec(ftype, "inp"), self.names.field(fname), "None")
            args = ", ".join(f"{self.names.field(fname)}={self.names.field(fname)}" for fname, _ in fields)
            self.w.line(f"return {cls}({args}), {self.ok()}")

        self.add(self.check_enc_sig(codec.name, cls), check_enc_struct)
        self.add(self.enc_sig(codec.name, cls), enc_struct)
        self.add(self.check_dec_sig(codec.name), check_dec_struct)
        self.add(self.dec_sig(codec.name, cls), dec_struct)

    def emit_enum(self, codec: EnumCodec) -> None:
        cls = self.names.named_type(codec.name)
        width = codec.tag_width
        tags = codec.tags
        variants = codec.variants

        def check_enc_enum() -> None:
            self.w.line("raw = int(value)")
            self.w.line("match raw:")
            with self.w.indent():
                for tag in tags:
                    self.w.line(f"case {format_enum_tag(tag, width)}:")
                    with self.w.indent():
                        self.w.line(f"return {self.classname}.{self.check_enc(f'u{width}')}(buf, out, raw)")
                self.w.line("case _:")
                with self.w.indent():
                    self.w.line(f"return {self.names.config_fn('make_error_invalid_enum')}(), out")

        def enc_enum() -> None:
            self.w.line(f"{self.classname}.{self.enc(f'u{width}')}(out, int(value))")

        def check_dec_enum() -> None:
            self.w.line("probe = inp.subview(0)")
            self.w.line(f"err = {self.classname}.{self.check_dec(f'u{width}')}(probe)")
            self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
            with self.w.indent():
                self.w.line("return err")
            self.take_decoded_check(f"{self.classname}.{self.dec(f'u{width}')}(inp)", "raw")
            self.w.line("match raw:")
            with self.w.indent():
                for tag in tags:
                    self.w.line(f"case {format_enum_tag(tag, width)}:")
                    with self.w.indent():
                        self.w.line("pass")
                self.w.line("case _:")
                with self.w.indent():
                    self.w.line(f"return {self.names.config_fn('make_error_invalid_enum')}()")
            self.w.line(f"return {self.names.config_fn('make_error_ok')}()")

        def dec_enum() -> None:
            self.take_decoded(f"{self.classname}.{self.dec(f'u{width}')}(inp)", "raw", f"{cls}.{self.names.enum_variant(variants[0])}")
            self.w.line("match raw:")
            with self.w.indent():
                for variant, tag in zip(variants, tags, strict=True):
                    self.w.line(f"case {format_enum_tag(tag, width)}:")
                    with self.w.indent():
                        self.w.line(f"return {cls}.{self.names.enum_variant(variant)}, {self.ok()}")
                self.w.line("case _:")
                with self.w.indent():
                    self.w.line(f"return {cls}.{self.names.enum_variant(variants[0])}, {self.ok()}")

        self.add(self.check_enc_sig(codec.name, cls), check_enc_enum)
        self.add(self.enc_sig(codec.name, cls), enc_enum)
        self.add(self.check_dec_sig(codec.name), check_dec_enum)
        self.add(self.dec_sig(codec.name, cls), dec_enum)

    def emit_alternative(self, codec: AlternativeCodec) -> None:
        cls = self.names.named_type(codec.name)
        width = codec.tag_width
        tags = codec.tags
        variants = codec.variants

        def check_enc_alt() -> None:
            self.w.line(f"match {self.names.config_fn('alternative_index')}(value):")
            with self.w.indent():
                for idx, ((_vname, vtype), tag) in enumerate(zip(variants, tags, strict=True)):
                    self.w.line(f"case {idx}:")
                    with self.w.indent():
                        self.w.line(f"err, out = {self.classname}.{self.check_enc(f'u{width}')}(buf, out, {format_enum_tag(tag, width)})")
                        self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
                        with self.w.indent():
                            self.w.line("return err, out")
                        alt = f"{self.names.config_fn('alternative_value')}(value, {idx})"
                        self.w.line(f"return {self.qcheck_enc(vtype, 'out', alt)}")
                self.w.line("case _:")
                with self.w.indent():
                    self.w.line(f"return {self.names.config_fn('make_error_invalid_variant')}(), out")

        def enc_alt() -> None:
            self.w.line(f"match {self.names.config_fn('alternative_index')}(value):")
            with self.w.indent():
                for idx, ((_vname, vtype), tag) in enumerate(zip(variants, tags, strict=True)):
                    self.w.line(f"case {idx}:")
                    with self.w.indent():
                        self.w.line(f"{self.classname}.{self.enc(f'u{width}')}(out, {format_enum_tag(tag, width)})")
                        self.w.line(self.qenc(vtype, "out", f"{self.names.config_fn('alternative_value')}(value, {idx})"))
                        self.w.line("return")
                self.w.line("case _:")
                with self.w.indent():
                    self.w.line("return")

        def check_dec_alt() -> None:
            self.w.line("probe = inp.subview(0)")
            self.w.line(f"err = {self.classname}.{self.check_dec(f'u{width}')}(probe)")
            self.w.line(f"if err != {self.names.config_fn('make_error_ok')}():")
            with self.w.indent():
                self.w.line("return err")
            self.take_decoded_check(f"{self.classname}.{self.dec(f'u{width}')}(inp)", "tag")
            self.w.line("match tag:")
            with self.w.indent():
                for (_vname, vtype), tag in zip(variants, tags, strict=True):
                    self.w.line(f"case {format_enum_tag(tag, width)}:")
                    with self.w.indent():
                        self.w.line(f"return {self.qcheck_dec(vtype, 'inp')}")
                self.w.line("case _:")
                with self.w.indent():
                    self.w.line(f"return {self.names.config_fn('make_error_invalid_variant')}()")

        def dec_alt() -> None:
            fail = "None"
            self.take_decoded(f"{self.classname}.{self.dec(f'u{width}')}(inp)", "tag", fail)
            self.w.line("match tag:")
            with self.w.indent():
                for idx, ((_vname, vtype), tag) in enumerate(zip(variants, tags, strict=True)):
                    self.w.line(f"case {format_enum_tag(tag, width)}:")
                    with self.w.indent():
                        self.take_decoded(self.qdec(vtype, "inp"), "alt", fail)
                        self.w.line(f"return {self.names.config_fn('make_alternative')}({idx}, alt), {self.ok()}")
                self.w.line("case _:")
                with self.w.indent():
                    self.take_decoded(self.qdec(variants[0][1], "inp"), "alt", fail)
                    self.w.line(f"return {self.names.config_fn('make_alternative')}(0, alt), {self.ok()}")

        self.add(self.check_enc_sig(codec.name, cls), check_enc_alt)
        self.add(self.enc_sig(codec.name, cls), enc_alt)
        self.add(self.check_dec_sig(codec.name), check_dec_alt)
        self.add(self.dec_sig(codec.name, cls), dec_alt)


def _codec_config_imports(names: Names, ir: Ir, usage_primitives: set[str], usage_lists: set[ListType], usage_maps: set[MapType], usage_sets: set[SetType], usage_named: set[str]) -> list[str]:
    config_names = [f"{names.config_class('error_type')}", f"{names.config_class('message_buffer_type')}"]
    if "string" in usage_primitives:
        config_names.append(f"{names.config_type('string_type')}")
        config_names.extend(names.config_fn(name) for name in ("string_data", "string_size"))
    if "bytes" in usage_primitives:
        config_names.append(f"{names.config_type('bytes_type')}")
        config_names.extend(names.config_fn(name) for name in ("bytes_data", "bytes_size"))
    if usage_lists:
        config_names.append(f"{names.config_type('list_type')}")
        config_names.extend(
            names.config_fn(name)
            for name in (
                "list_begin",
                "list_clear",
                "list_end",
                "list_iterator_ne",
                "list_iterator_next",
                "list_iterator_value",
                "list_push_back",
                "list_reserve",
                "list_size",
            )
        )
    if usage_maps:
        config_names.append(f"{names.config_type('map_type')}")
        config_names.extend(
            names.config_fn(name)
            for name in (
                "map_begin",
                "map_clear",
                "map_end",
                "map_insert",
                "map_iterator_key",
                "map_iterator_ne",
                "map_iterator_next",
                "map_iterator_value",
                "map_size",
            )
        )
    if usage_sets:
        config_names.append(f"{names.config_type('set_type')}")
        config_names.extend(
            names.config_fn(name)
            for name in (
                "set_begin",
                "set_clear",
                "set_end",
                "set_insert",
                "set_iterator_ne",
                "set_iterator_next",
                "set_iterator_value",
                "set_reserve",
                "set_size",
            )
        )
    if any(isinstance(ir.schema.data_types[name], AlternativeDef) for name in usage_named):
        config_names.append(f"{names.config_type('alternative_type')}")
        config_names.extend(names.config_fn(name) for name in ("alternative_index", "alternative_value", "make_alternative"))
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
    w = Writer.python()
    w.line("# DO NOT EDIT - frpc generated file")
    w.line()
    w.line("import struct")
    w.line()
    w.line(f"from {config_import} import {', '.join(_codec_config_imports(names, ir, usage.primitives, usage.lists, usage.maps, usage.sets, usage.named))}")
    builtins: set[str] = set()
    containers: set[str] = set()
    named: set[str] = set()
    for list_ty in usage.lists:
        collect_py_names(names, list_ty, builtins, containers, named)
    for map_ty in usage.maps:
        collect_py_names(names, map_ty, builtins, containers, named)
    for set_ty in usage.sets:
        collect_py_names(names, set_ty, builtins, containers, named)
    type_names = named_type_names(names, ir) + sorted(builtins)
    if type_names:
        w.line(f"from {types_import} import {', '.join(type_names)}")
    w.line()
    w.line(f"class {classname}:")
    w.push()
    w.line()
    w.line("@staticmethod")
    w.line(f"def _ensure_view(buf: {names.config_class('message_buffer_type')}, out: {names.config_class('message_buffer_type')}.{names.config_class('view_type')}, need: int) -> tuple[bool, {names.config_class('message_buffer_type')}.{names.config_class('view_type')}]:")
    with w.indent():
        w.line("if len(out) >= need:")
        with w.indent():
            w.line("return True, out")
        w.line("offset = len(buf) - len(out)")
        w.line("if not buf.reserve(offset + need) or not buf.resize(offset + need):")
        with w.indent():
            w.line("return False, out")
        w.line("return True, buf.view(offset, need)")

    printer = CodecPrinter(w, names, classname, name_prefix)
    for unit in codec_units:
        printer.emit_unit(unit)

    w.pop()
    w.line()
    return w.text()
