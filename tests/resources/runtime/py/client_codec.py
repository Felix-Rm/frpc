# DO NOT EDIT - frpc generated file

import struct

from .client_config import ErrorType, MessageBufferType, StringType, BytesType, ListType, MapType, AlternativeType, make_error_incomplete, make_error_invalid_enum, make_error_invalid_variant, make_error_msg_too_long, make_error_ok
from .client_types import StructType, Alternative, EnumType, BuiltinI32, BuiltinString

class Codec:

    @staticmethod
    def _ensure_view(buf: MessageBufferType, out: MessageBufferType.ViewType, need: int) -> tuple[bool, MessageBufferType.ViewType]:
        if len(out) >= need:
            return True, out
        offset = len(buf) - len(out)
        if not buf.reserve(offset + need) or not buf.resize(offset + need):
            return False, out
        return True, buf.view(offset, need)

    @staticmethod
    def check_encode_frpc_bool(buf: MessageBufferType, out: MessageBufferType.ViewType, value: bool) -> tuple[ErrorType, MessageBufferType.ViewType]:
        del value
        grown, out = Codec._ensure_view(buf, out, 1)
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(1)
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_bool(out: MessageBufferType.ViewType, value: bool) -> None:
        out[0] = 1 if value else 0
        out.advance(1)

    @staticmethod
    def check_decode_frpc_bool(inp: MessageBufferType.ViewType) -> ErrorType:
        if len(inp) < 1:
            return make_error_incomplete()
        inp.advance(1)
        return make_error_ok()

    @staticmethod
    def decode_frpc_bool(inp: MessageBufferType.ViewType) -> bool:
        value = inp[0] != 0
        inp.advance(1)
        return value

    @staticmethod
    def check_encode_frpc_i8(buf: MessageBufferType, out: MessageBufferType.ViewType, value: int) -> tuple[ErrorType, MessageBufferType.ViewType]:
        del value
        grown, out = Codec._ensure_view(buf, out, 1)
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(1)
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_i8(out: MessageBufferType.ViewType, value: int) -> None:
        raw = value & 0xFF
        out[0] = (raw >> 0) & 0xFF
        out.advance(1)

    @staticmethod
    def check_decode_frpc_i8(inp: MessageBufferType.ViewType) -> ErrorType:
        if len(inp) < 1:
            return make_error_incomplete()
        inp.advance(1)
        return make_error_ok()

    @staticmethod
    def decode_frpc_i8(inp: MessageBufferType.ViewType) -> int:
        raw = 0
        raw |= inp[0] << 0
        inp.advance(1)
        if raw >= 0x80:
            raw -= 0x100
        return raw

    @staticmethod
    def check_encode_frpc_i16(buf: MessageBufferType, out: MessageBufferType.ViewType, value: int) -> tuple[ErrorType, MessageBufferType.ViewType]:
        del value
        grown, out = Codec._ensure_view(buf, out, 2)
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(2)
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_i16(out: MessageBufferType.ViewType, value: int) -> None:
        raw = value & 0xFFFF
        out[0] = (raw >> 0) & 0xFF
        out[1] = (raw >> 8) & 0xFF
        out.advance(2)

    @staticmethod
    def check_decode_frpc_i16(inp: MessageBufferType.ViewType) -> ErrorType:
        if len(inp) < 2:
            return make_error_incomplete()
        inp.advance(2)
        return make_error_ok()

    @staticmethod
    def decode_frpc_i16(inp: MessageBufferType.ViewType) -> int:
        raw = 0
        raw |= inp[0] << 0
        raw |= inp[1] << 8
        inp.advance(2)
        if raw >= 0x8000:
            raw -= 0x10000
        return raw

    @staticmethod
    def check_encode_frpc_i32(buf: MessageBufferType, out: MessageBufferType.ViewType, value: int) -> tuple[ErrorType, MessageBufferType.ViewType]:
        del value
        grown, out = Codec._ensure_view(buf, out, 4)
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(4)
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_i32(out: MessageBufferType.ViewType, value: int) -> None:
        raw = value & 0xFFFFFFFF
        out[0] = (raw >> 0) & 0xFF
        out[1] = (raw >> 8) & 0xFF
        out[2] = (raw >> 16) & 0xFF
        out[3] = (raw >> 24) & 0xFF
        out.advance(4)

    @staticmethod
    def check_decode_frpc_i32(inp: MessageBufferType.ViewType) -> ErrorType:
        if len(inp) < 4:
            return make_error_incomplete()
        inp.advance(4)
        return make_error_ok()

    @staticmethod
    def decode_frpc_i32(inp: MessageBufferType.ViewType) -> int:
        raw = 0
        raw |= inp[0] << 0
        raw |= inp[1] << 8
        raw |= inp[2] << 16
        raw |= inp[3] << 24
        inp.advance(4)
        if raw >= 0x80000000:
            raw -= 0x100000000
        return raw

    @staticmethod
    def check_encode_frpc_i64(buf: MessageBufferType, out: MessageBufferType.ViewType, value: int) -> tuple[ErrorType, MessageBufferType.ViewType]:
        del value
        grown, out = Codec._ensure_view(buf, out, 8)
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(8)
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_i64(out: MessageBufferType.ViewType, value: int) -> None:
        raw = value & 0xFFFFFFFFFFFFFFFF
        out[0] = (raw >> 0) & 0xFF
        out[1] = (raw >> 8) & 0xFF
        out[2] = (raw >> 16) & 0xFF
        out[3] = (raw >> 24) & 0xFF
        out[4] = (raw >> 32) & 0xFF
        out[5] = (raw >> 40) & 0xFF
        out[6] = (raw >> 48) & 0xFF
        out[7] = (raw >> 56) & 0xFF
        out.advance(8)

    @staticmethod
    def check_decode_frpc_i64(inp: MessageBufferType.ViewType) -> ErrorType:
        if len(inp) < 8:
            return make_error_incomplete()
        inp.advance(8)
        return make_error_ok()

    @staticmethod
    def decode_frpc_i64(inp: MessageBufferType.ViewType) -> int:
        raw = 0
        raw |= inp[0] << 0
        raw |= inp[1] << 8
        raw |= inp[2] << 16
        raw |= inp[3] << 24
        raw |= inp[4] << 32
        raw |= inp[5] << 40
        raw |= inp[6] << 48
        raw |= inp[7] << 56
        inp.advance(8)
        if raw >= 0x8000000000000000:
            raw -= 0x10000000000000000
        return raw

    @staticmethod
    def check_encode_frpc_u8(buf: MessageBufferType, out: MessageBufferType.ViewType, value: int) -> tuple[ErrorType, MessageBufferType.ViewType]:
        del value
        grown, out = Codec._ensure_view(buf, out, 1)
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(1)
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_u8(out: MessageBufferType.ViewType, value: int) -> None:
        raw = value & 0xFF
        out[0] = (raw >> 0) & 0xFF
        out.advance(1)

    @staticmethod
    def check_decode_frpc_u8(inp: MessageBufferType.ViewType) -> ErrorType:
        if len(inp) < 1:
            return make_error_incomplete()
        inp.advance(1)
        return make_error_ok()

    @staticmethod
    def decode_frpc_u8(inp: MessageBufferType.ViewType) -> int:
        raw = 0
        raw |= inp[0] << 0
        inp.advance(1)
        return raw

    @staticmethod
    def check_encode_frpc_u16(buf: MessageBufferType, out: MessageBufferType.ViewType, value: int) -> tuple[ErrorType, MessageBufferType.ViewType]:
        del value
        grown, out = Codec._ensure_view(buf, out, 2)
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(2)
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_u16(out: MessageBufferType.ViewType, value: int) -> None:
        raw = value & 0xFFFF
        out[0] = (raw >> 0) & 0xFF
        out[1] = (raw >> 8) & 0xFF
        out.advance(2)

    @staticmethod
    def check_decode_frpc_u16(inp: MessageBufferType.ViewType) -> ErrorType:
        if len(inp) < 2:
            return make_error_incomplete()
        inp.advance(2)
        return make_error_ok()

    @staticmethod
    def decode_frpc_u16(inp: MessageBufferType.ViewType) -> int:
        raw = 0
        raw |= inp[0] << 0
        raw |= inp[1] << 8
        inp.advance(2)
        return raw

    @staticmethod
    def check_encode_frpc_u32(buf: MessageBufferType, out: MessageBufferType.ViewType, value: int) -> tuple[ErrorType, MessageBufferType.ViewType]:
        del value
        grown, out = Codec._ensure_view(buf, out, 4)
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(4)
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_u32(out: MessageBufferType.ViewType, value: int) -> None:
        raw = value & 0xFFFFFFFF
        out[0] = (raw >> 0) & 0xFF
        out[1] = (raw >> 8) & 0xFF
        out[2] = (raw >> 16) & 0xFF
        out[3] = (raw >> 24) & 0xFF
        out.advance(4)

    @staticmethod
    def check_decode_frpc_u32(inp: MessageBufferType.ViewType) -> ErrorType:
        if len(inp) < 4:
            return make_error_incomplete()
        inp.advance(4)
        return make_error_ok()

    @staticmethod
    def decode_frpc_u32(inp: MessageBufferType.ViewType) -> int:
        raw = 0
        raw |= inp[0] << 0
        raw |= inp[1] << 8
        raw |= inp[2] << 16
        raw |= inp[3] << 24
        inp.advance(4)
        return raw

    @staticmethod
    def check_encode_frpc_u64(buf: MessageBufferType, out: MessageBufferType.ViewType, value: int) -> tuple[ErrorType, MessageBufferType.ViewType]:
        del value
        grown, out = Codec._ensure_view(buf, out, 8)
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(8)
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_u64(out: MessageBufferType.ViewType, value: int) -> None:
        raw = value & 0xFFFFFFFFFFFFFFFF
        out[0] = (raw >> 0) & 0xFF
        out[1] = (raw >> 8) & 0xFF
        out[2] = (raw >> 16) & 0xFF
        out[3] = (raw >> 24) & 0xFF
        out[4] = (raw >> 32) & 0xFF
        out[5] = (raw >> 40) & 0xFF
        out[6] = (raw >> 48) & 0xFF
        out[7] = (raw >> 56) & 0xFF
        out.advance(8)

    @staticmethod
    def check_decode_frpc_u64(inp: MessageBufferType.ViewType) -> ErrorType:
        if len(inp) < 8:
            return make_error_incomplete()
        inp.advance(8)
        return make_error_ok()

    @staticmethod
    def decode_frpc_u64(inp: MessageBufferType.ViewType) -> int:
        raw = 0
        raw |= inp[0] << 0
        raw |= inp[1] << 8
        raw |= inp[2] << 16
        raw |= inp[3] << 24
        raw |= inp[4] << 32
        raw |= inp[5] << 40
        raw |= inp[6] << 48
        raw |= inp[7] << 56
        inp.advance(8)
        return raw

    @staticmethod
    def check_encode_frpc_f32(buf: MessageBufferType, out: MessageBufferType.ViewType, value: float) -> tuple[ErrorType, MessageBufferType.ViewType]:
        raw = int.from_bytes(struct.pack('<f', value), 'little')
        return Codec.check_encode_frpc_u32(buf, out, raw)

    @staticmethod
    def encode_frpc_f32(out: MessageBufferType.ViewType, value: float) -> None:
        raw = int.from_bytes(struct.pack('<f', value), 'little')
        Codec.encode_frpc_u32(out, raw)

    @staticmethod
    def check_decode_frpc_f32(inp: MessageBufferType.ViewType) -> ErrorType:
        return Codec.check_decode_frpc_u32(inp)

    @staticmethod
    def decode_frpc_f32(inp: MessageBufferType.ViewType) -> float:
        raw = Codec.decode_frpc_u32(inp)
        return struct.unpack('<f', raw.to_bytes(4, 'little'))[0]

    @staticmethod
    def check_encode_frpc_f64(buf: MessageBufferType, out: MessageBufferType.ViewType, value: float) -> tuple[ErrorType, MessageBufferType.ViewType]:
        raw = int.from_bytes(struct.pack('<d', value), 'little')
        return Codec.check_encode_frpc_u64(buf, out, raw)

    @staticmethod
    def encode_frpc_f64(out: MessageBufferType.ViewType, value: float) -> None:
        raw = int.from_bytes(struct.pack('<d', value), 'little')
        Codec.encode_frpc_u64(out, raw)

    @staticmethod
    def check_decode_frpc_f64(inp: MessageBufferType.ViewType) -> ErrorType:
        return Codec.check_decode_frpc_u64(inp)

    @staticmethod
    def decode_frpc_f64(inp: MessageBufferType.ViewType) -> float:
        raw = Codec.decode_frpc_u64(inp)
        return struct.unpack('<d', raw.to_bytes(8, 'little'))[0]

    @staticmethod
    def check_encode_frpc_size(buf: MessageBufferType, out: MessageBufferType.ViewType, value: int) -> tuple[ErrorType, MessageBufferType.ViewType]:
        need = 1
        v = value
        while v >= 0x80:
            need += 1
            v >>= 7
        grown, out = Codec._ensure_view(buf, out, need)
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(need)
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_size(out: MessageBufferType.ViewType, value: int) -> None:
        while True:
            byte = value & 0x7F
            value >>= 7
            if value != 0:
                byte |= 0x80
            out[0] = byte
            out.advance(1)
            if (byte & 0x80) == 0:
                return

    @staticmethod
    def check_decode_frpc_size(inp: MessageBufferType.ViewType) -> ErrorType:
        for _shift in range(0, 64, 7):
            if len(inp) < 1:
                return make_error_incomplete()
            byte = inp[0]
            inp.advance(1)
            if (byte & 0x80) == 0:
                return make_error_ok()
        return make_error_incomplete()

    @staticmethod
    def decode_frpc_size(inp: MessageBufferType.ViewType) -> int:
        value = 0
        for shift in range(0, 64, 7):
            byte = inp[0]
            inp.advance(1)
            value |= (byte & 0x7F) << shift
            if (byte & 0x80) == 0:
                return value
        return value

    @staticmethod
    def check_encode_frpc_string(buf: MessageBufferType, out: MessageBufferType.ViewType, value: StringType) -> tuple[ErrorType, MessageBufferType.ViewType]:
        err, out = Codec.check_encode_frpc_size(buf, out, len(value))
        if err != make_error_ok():
            return err, out
        grown, out = Codec._ensure_view(buf, out, len(value))
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(len(value))
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_string(out: MessageBufferType.ViewType, value: StringType) -> None:
        Codec.encode_frpc_size(out, len(value))
        if len(value):
            out.data()[: len(value)] = value.data()
        out.advance(len(value))

    @staticmethod
    def check_decode_frpc_string(inp: MessageBufferType.ViewType) -> ErrorType:
        probe = inp.subview(0)
        err = Codec.check_decode_frpc_size(probe)
        if err != make_error_ok():
            return err
        size = Codec.decode_frpc_size(inp)
        if size > len(inp):
            return make_error_incomplete()
        inp.advance(size)
        return make_error_ok()

    @staticmethod
    def decode_frpc_string(inp: MessageBufferType.ViewType) -> StringType:
        size = Codec.decode_frpc_size(inp)
        value = StringType()
        if not value.resize(size):
            return value
        if size:
            value.data()[:] = inp.data()[:size]
        inp.advance(size)
        return value

    @staticmethod
    def check_encode_frpc_bytes(buf: MessageBufferType, out: MessageBufferType.ViewType, value: BytesType) -> tuple[ErrorType, MessageBufferType.ViewType]:
        err, out = Codec.check_encode_frpc_size(buf, out, len(value))
        if err != make_error_ok():
            return err, out
        grown, out = Codec._ensure_view(buf, out, len(value))
        if not grown:
            return make_error_msg_too_long(), out
        out.advance(len(value))
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_bytes(out: MessageBufferType.ViewType, value: BytesType) -> None:
        Codec.encode_frpc_size(out, len(value))
        if len(value):
            out.data()[: len(value)] = value.data()
        out.advance(len(value))

    @staticmethod
    def check_decode_frpc_bytes(inp: MessageBufferType.ViewType) -> ErrorType:
        probe = inp.subview(0)
        err = Codec.check_decode_frpc_size(probe)
        if err != make_error_ok():
            return err
        size = Codec.decode_frpc_size(inp)
        if size > len(inp):
            return make_error_incomplete()
        inp.advance(size)
        return make_error_ok()

    @staticmethod
    def decode_frpc_bytes(inp: MessageBufferType.ViewType) -> BytesType:
        size = Codec.decode_frpc_size(inp)
        value = BytesType()
        if not value.resize(size):
            return value
        if size:
            value.data()[:] = inp.data()[:size]
        inp.advance(size)
        return value

    @staticmethod
    def check_encode_frpc_list_frpc_enum_type(buf: MessageBufferType, out: MessageBufferType.ViewType, value: ListType[EnumType]) -> tuple[ErrorType, MessageBufferType.ViewType]:
        err, out = Codec.check_encode_frpc_size(buf, out, len(value))
        if err != make_error_ok():
            return err, out
        for item in value:
            err, out = Codec.check_encode_frpc_enum_type(buf, out, item)
            if err != make_error_ok():
                return err, out
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_list_frpc_enum_type(out: MessageBufferType.ViewType, value: ListType[EnumType]) -> None:
        Codec.encode_frpc_size(out, len(value))
        for item in value:
            Codec.encode_frpc_enum_type(out, item)

    @staticmethod
    def check_decode_frpc_list_frpc_enum_type(inp: MessageBufferType.ViewType) -> ErrorType:
        probe = inp.subview(0)
        err = Codec.check_decode_frpc_size(probe)
        if err != make_error_ok():
            return err
        size = Codec.decode_frpc_size(inp)
        for _ in range(size):
            err = Codec.check_decode_frpc_enum_type(inp)
            if err != make_error_ok():
                return err
        return make_error_ok()

    @staticmethod
    def decode_frpc_list_frpc_enum_type(inp: MessageBufferType.ViewType) -> ListType[EnumType]:
        size = Codec.decode_frpc_size(inp)
        value = ListType[EnumType]()
        value.clear()
        if not value.reserve(size):
            return value
        for _ in range(size):
            value.push_back(Codec.decode_frpc_enum_type(inp))
        return value

    @staticmethod
    def check_encode_frpc_list_frpc_string(buf: MessageBufferType, out: MessageBufferType.ViewType, value: ListType[BuiltinString]) -> tuple[ErrorType, MessageBufferType.ViewType]:
        err, out = Codec.check_encode_frpc_size(buf, out, len(value))
        if err != make_error_ok():
            return err, out
        for item in value:
            err, out = Codec.check_encode_frpc_string(buf, out, item)
            if err != make_error_ok():
                return err, out
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_list_frpc_string(out: MessageBufferType.ViewType, value: ListType[BuiltinString]) -> None:
        Codec.encode_frpc_size(out, len(value))
        for item in value:
            Codec.encode_frpc_string(out, item)

    @staticmethod
    def check_decode_frpc_list_frpc_string(inp: MessageBufferType.ViewType) -> ErrorType:
        probe = inp.subview(0)
        err = Codec.check_decode_frpc_size(probe)
        if err != make_error_ok():
            return err
        size = Codec.decode_frpc_size(inp)
        for _ in range(size):
            err = Codec.check_decode_frpc_string(inp)
            if err != make_error_ok():
                return err
        return make_error_ok()

    @staticmethod
    def decode_frpc_list_frpc_string(inp: MessageBufferType.ViewType) -> ListType[BuiltinString]:
        size = Codec.decode_frpc_size(inp)
        value = ListType[BuiltinString]()
        value.clear()
        if not value.reserve(size):
            return value
        for _ in range(size):
            value.push_back(Codec.decode_frpc_string(inp))
        return value

    @staticmethod
    def check_encode_frpc_list_frpc_struct_type(buf: MessageBufferType, out: MessageBufferType.ViewType, value: ListType[StructType]) -> tuple[ErrorType, MessageBufferType.ViewType]:
        err, out = Codec.check_encode_frpc_size(buf, out, len(value))
        if err != make_error_ok():
            return err, out
        for item in value:
            err, out = Codec.check_encode_frpc_struct_type(buf, out, item)
            if err != make_error_ok():
                return err, out
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_list_frpc_struct_type(out: MessageBufferType.ViewType, value: ListType[StructType]) -> None:
        Codec.encode_frpc_size(out, len(value))
        for item in value:
            Codec.encode_frpc_struct_type(out, item)

    @staticmethod
    def check_decode_frpc_list_frpc_struct_type(inp: MessageBufferType.ViewType) -> ErrorType:
        probe = inp.subview(0)
        err = Codec.check_decode_frpc_size(probe)
        if err != make_error_ok():
            return err
        size = Codec.decode_frpc_size(inp)
        for _ in range(size):
            err = Codec.check_decode_frpc_struct_type(inp)
            if err != make_error_ok():
                return err
        return make_error_ok()

    @staticmethod
    def decode_frpc_list_frpc_struct_type(inp: MessageBufferType.ViewType) -> ListType[StructType]:
        size = Codec.decode_frpc_size(inp)
        value = ListType[StructType]()
        value.clear()
        if not value.reserve(size):
            return value
        for _ in range(size):
            value.push_back(Codec.decode_frpc_struct_type(inp))
        return value

    @staticmethod
    def check_encode_frpc_map_frpc_string_frpc_i32(buf: MessageBufferType, out: MessageBufferType.ViewType, value: MapType[BuiltinString, BuiltinI32]) -> tuple[ErrorType, MessageBufferType.ViewType]:
        err, out = Codec.check_encode_frpc_size(buf, out, len(value))
        if err != make_error_ok():
            return err, out
        for entry in value:
            err, out = Codec.check_encode_frpc_string(buf, out, entry.key())
            if err != make_error_ok():
                return err, out
            err, out = Codec.check_encode_frpc_i32(buf, out, entry.value())
            if err != make_error_ok():
                return err, out
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_map_frpc_string_frpc_i32(out: MessageBufferType.ViewType, value: MapType[BuiltinString, BuiltinI32]) -> None:
        Codec.encode_frpc_size(out, len(value))
        for entry in value:
            Codec.encode_frpc_string(out, entry.key())
            Codec.encode_frpc_i32(out, entry.value())

    @staticmethod
    def check_decode_frpc_map_frpc_string_frpc_i32(inp: MessageBufferType.ViewType) -> ErrorType:
        probe = inp.subview(0)
        err = Codec.check_decode_frpc_size(probe)
        if err != make_error_ok():
            return err
        size = Codec.decode_frpc_size(inp)
        for _ in range(size):
            err = Codec.check_decode_frpc_string(inp)
            if err != make_error_ok():
                return err
            err = Codec.check_decode_frpc_i32(inp)
            if err != make_error_ok():
                return err
        return make_error_ok()

    @staticmethod
    def decode_frpc_map_frpc_string_frpc_i32(inp: MessageBufferType.ViewType) -> MapType[BuiltinString, BuiltinI32]:
        size = Codec.decode_frpc_size(inp)
        value = MapType[BuiltinString, BuiltinI32]()
        value.clear()
        for _ in range(size):
            key = Codec.decode_frpc_string(inp)
            val = Codec.decode_frpc_i32(inp)
            value.insert(key, val)
        return value

    @staticmethod
    def check_encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(buf: MessageBufferType, out: MessageBufferType.ViewType, value: MapType[BuiltinString, ListType[EnumType]]) -> tuple[ErrorType, MessageBufferType.ViewType]:
        err, out = Codec.check_encode_frpc_size(buf, out, len(value))
        if err != make_error_ok():
            return err, out
        for entry in value:
            err, out = Codec.check_encode_frpc_string(buf, out, entry.key())
            if err != make_error_ok():
                return err, out
            err, out = Codec.check_encode_frpc_list_frpc_enum_type(buf, out, entry.value())
            if err != make_error_ok():
                return err, out
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(out: MessageBufferType.ViewType, value: MapType[BuiltinString, ListType[EnumType]]) -> None:
        Codec.encode_frpc_size(out, len(value))
        for entry in value:
            Codec.encode_frpc_string(out, entry.key())
            Codec.encode_frpc_list_frpc_enum_type(out, entry.value())

    @staticmethod
    def check_decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(inp: MessageBufferType.ViewType) -> ErrorType:
        probe = inp.subview(0)
        err = Codec.check_decode_frpc_size(probe)
        if err != make_error_ok():
            return err
        size = Codec.decode_frpc_size(inp)
        for _ in range(size):
            err = Codec.check_decode_frpc_string(inp)
            if err != make_error_ok():
                return err
            err = Codec.check_decode_frpc_list_frpc_enum_type(inp)
            if err != make_error_ok():
                return err
        return make_error_ok()

    @staticmethod
    def decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(inp: MessageBufferType.ViewType) -> MapType[BuiltinString, ListType[EnumType]]:
        size = Codec.decode_frpc_size(inp)
        value = MapType[BuiltinString, ListType[EnumType]]()
        value.clear()
        for _ in range(size):
            key = Codec.decode_frpc_string(inp)
            val = Codec.decode_frpc_list_frpc_enum_type(inp)
            value.insert(key, val)
        return value

    @staticmethod
    def check_encode_frpc_struct_type(buf: MessageBufferType, out: MessageBufferType.ViewType, value: StructType) -> tuple[ErrorType, MessageBufferType.ViewType]:
        err, out = Codec.check_encode_frpc_string(buf, out, value.text)
        if err != make_error_ok():
            return err, out
        err, out = Codec.check_encode_frpc_i64(buf, out, value.number)
        if err != make_error_ok():
            return err, out
        return make_error_ok(), out

    @staticmethod
    def encode_frpc_struct_type(out: MessageBufferType.ViewType, value: StructType) -> None:
        Codec.encode_frpc_string(out, value.text)
        Codec.encode_frpc_i64(out, value.number)

    @staticmethod
    def check_decode_frpc_struct_type(inp: MessageBufferType.ViewType) -> ErrorType:
        err = Codec.check_decode_frpc_string(inp)
        if err != make_error_ok():
            return err
        err = Codec.check_decode_frpc_i64(inp)
        if err != make_error_ok():
            return err
        return make_error_ok()

    @staticmethod
    def decode_frpc_struct_type(inp: MessageBufferType.ViewType) -> StructType:
        return StructType(
            text=Codec.decode_frpc_string(inp),
            number=Codec.decode_frpc_i64(inp),
        )

    @staticmethod
    def check_encode_frpc_alternative(buf: MessageBufferType, out: MessageBufferType.ViewType, value: Alternative) -> tuple[ErrorType, MessageBufferType.ViewType]:
        match value.index():
            case 0:
                err, out = Codec.check_encode_frpc_u8(buf, out, 0x26)
                if err != make_error_ok():
                    return err, out
                return Codec.check_encode_frpc_struct_type(buf, out, value.value(0))
            case 1:
                err, out = Codec.check_encode_frpc_u8(buf, out, 0x7e)
                if err != make_error_ok():
                    return err, out
                return Codec.check_encode_frpc_string(buf, out, value.value(1))
            case _:
                return make_error_invalid_variant(), out

    @staticmethod
    def encode_frpc_alternative(out: MessageBufferType.ViewType, value: Alternative) -> None:
        match value.index():
            case 0:
                Codec.encode_frpc_u8(out, 0x26)
                Codec.encode_frpc_struct_type(out, value.value(0))
                return
            case 1:
                Codec.encode_frpc_u8(out, 0x7e)
                Codec.encode_frpc_string(out, value.value(1))
                return
            case _:
                return

    @staticmethod
    def check_decode_frpc_alternative(inp: MessageBufferType.ViewType) -> ErrorType:
        probe = inp.subview(0)
        err = Codec.check_decode_frpc_u8(probe)
        if err != make_error_ok():
            return err
        tag = Codec.decode_frpc_u8(inp)
        match tag:
            case 0x26:
                return Codec.check_decode_frpc_struct_type(inp)
            case 0x7e:
                return Codec.check_decode_frpc_string(inp)
            case _:
                return make_error_invalid_variant()

    @staticmethod
    def decode_frpc_alternative(inp: MessageBufferType.ViewType) -> Alternative:
        tag = Codec.decode_frpc_u8(inp)
        match tag:
            case 0x26:
                return AlternativeType(0, Codec.decode_frpc_struct_type(inp))
            case 0x7e:
                return AlternativeType(1, Codec.decode_frpc_string(inp))
            case _:
                return AlternativeType(0, Codec.decode_frpc_struct_type(inp))

    @staticmethod
    def check_encode_frpc_enum_type(buf: MessageBufferType, out: MessageBufferType.ViewType, value: EnumType) -> tuple[ErrorType, MessageBufferType.ViewType]:
        raw = int(value)
        match raw:
            case 0x2b:
                return Codec.check_encode_frpc_u8(buf, out, raw)
            case 0xa7:
                return Codec.check_encode_frpc_u8(buf, out, raw)
            case 0x6a:
                return Codec.check_encode_frpc_u8(buf, out, raw)
            case _:
                return make_error_invalid_enum(), out

    @staticmethod
    def encode_frpc_enum_type(out: MessageBufferType.ViewType, value: EnumType) -> None:
        Codec.encode_frpc_u8(out, int(value))

    @staticmethod
    def check_decode_frpc_enum_type(inp: MessageBufferType.ViewType) -> ErrorType:
        probe = inp.subview(0)
        err = Codec.check_decode_frpc_u8(probe)
        if err != make_error_ok():
            return err
        raw = Codec.decode_frpc_u8(inp)
        match raw:
            case 0x2b:
                pass
            case 0xa7:
                pass
            case 0x6a:
                pass
            case _:
                return make_error_invalid_enum()
        return make_error_ok()

    @staticmethod
    def decode_frpc_enum_type(inp: MessageBufferType.ViewType) -> EnumType:
        raw = Codec.decode_frpc_u8(inp)
        match raw:
            case 0x2b:
                return EnumType.Alpha
            case 0xa7:
                return EnumType.Beta
            case 0x6a:
                return EnumType.Gamma
            case _:
                return EnumType.Alpha

