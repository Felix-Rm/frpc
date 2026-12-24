from .server_types import (
    Alternative,
    EnumType,
    StructType,
    BuiltinBool,
    BuiltinBytes,
    BuiltinF32,
    BuiltinF64,
    BuiltinI8,
    BuiltinI16,
    BuiltinI32,
    BuiltinI64,
    BuiltinString,
    BuiltinU8,
    BuiltinU16,
    BuiltinU32,
    BuiltinU64,
)
from .server_config import AlternativeType, BytesType, ListType, MapType, StringType
from .server_inbound_api import InboundApi


class ServerBuiltins(InboundApi.Builtins):
    def __init__(self) -> None:
        super().__init__()
        self.last_u16 = 0

    def empty(self) -> None:
        return None

    def set_bool(self, value: BuiltinBool) -> None:
        del value

    def set_bool_reply(self, value: BuiltinBool) -> None:
        del value

    def get_bool(self) -> BuiltinBool:
        return True

    def echo_bool(self, value: BuiltinBool) -> BuiltinBool:
        return value

    def set_bytes(self, value: BuiltinBytes) -> None:
        del value

    def set_bytes_reply(self, value: BuiltinBytes) -> None:
        del value

    def get_bytes(self) -> BuiltinBytes:
        return BytesType(b"\x01\x02\x03")

    def echo_bytes(self, value: BuiltinBytes) -> BuiltinBytes:
        return value

    def set_f32(self, value: BuiltinF32) -> None:
        del value

    def set_f32_reply(self, value: BuiltinF32) -> None:
        del value

    def get_f32(self) -> BuiltinF32:
        return 1.5

    def echo_f32(self, value: BuiltinF32) -> BuiltinF32:
        return value

    def set_f64(self, value: BuiltinF64) -> None:
        del value

    def set_f64_reply(self, value: BuiltinF64) -> None:
        del value

    def get_f64(self) -> BuiltinF64:
        return 2.5

    def echo_f64(self, value: BuiltinF64) -> BuiltinF64:
        return value

    def set_i16(self, value: BuiltinI16) -> None:
        del value

    def set_i16_reply(self, value: BuiltinI16) -> None:
        del value

    def get_i16(self) -> BuiltinI16:
        return -16

    def echo_i16(self, value: BuiltinI16) -> BuiltinI16:
        return value

    def set_i32(self, value: BuiltinI32) -> None:
        del value

    def set_i32_reply(self, value: BuiltinI32) -> None:
        del value

    def get_i32(self) -> BuiltinI32:
        return -32

    def echo_i32(self, value: BuiltinI32) -> BuiltinI32:
        return value

    def set_i64(self, value: BuiltinI64) -> None:
        del value

    def set_i64_reply(self, value: BuiltinI64) -> None:
        del value

    def get_i64(self) -> BuiltinI64:
        return -64

    def echo_i64(self, value: BuiltinI64) -> BuiltinI64:
        return value

    def set_i8(self, value: BuiltinI8) -> None:
        del value

    def set_i8_reply(self, value: BuiltinI8) -> None:
        del value

    def get_i8(self) -> BuiltinI8:
        return -8

    def echo_i8(self, value: BuiltinI8) -> BuiltinI8:
        return value

    def set_string(self, value: BuiltinString) -> None:
        del value

    def set_string_reply(self, value: BuiltinString) -> None:
        del value

    def get_string(self) -> BuiltinString:
        return StringType("hello")

    def echo_string(self, value: BuiltinString) -> BuiltinString:
        return value

    def set_u16(self, value: BuiltinU16) -> None:
        self.last_u16 = value

    def set_u16_reply(self, value: BuiltinU16) -> None:
        self.last_u16 = value

    def get_u16(self) -> BuiltinU16:
        return 42

    def echo_u16(self, value: BuiltinU16) -> BuiltinU16:
        return value

    def set_u32(self, value: BuiltinU32) -> None:
        del value

    def set_u32_reply(self, value: BuiltinU32) -> None:
        del value

    def get_u32(self) -> BuiltinU32:
        return 32

    def echo_u32(self, value: BuiltinU32) -> BuiltinU32:
        return value

    def set_u64(self, value: BuiltinU64) -> None:
        del value

    def set_u64_reply(self, value: BuiltinU64) -> None:
        del value

    def get_u64(self) -> BuiltinU64:
        return 64

    def echo_u64(self, value: BuiltinU64) -> BuiltinU64:
        return value

    def set_u8(self, value: BuiltinU8) -> None:
        del value

    def set_u8_reply(self, value: BuiltinU8) -> None:
        del value

    def get_u8(self) -> BuiltinU8:
        return 8

    def echo_u8(self, value: BuiltinU8) -> BuiltinU8:
        return value

class ServerUser(InboundApi.UserDefined):
    def set_struct(self, value: StructType) -> None:
        del value

    def set_struct_reply(self, value: StructType) -> None:
        del value

    def get_struct(self) -> StructType:
        return StructType(StringType("tok"), 99)

    def echo_struct(self, value: StructType) -> StructType:
        return value

    def set_enum(self, value: EnumType) -> None:
        del value

    def set_enum_reply(self, value: EnumType) -> None:
        del value

    def get_enum(self) -> EnumType:
        return EnumType.Alpha

    def echo_enum(self, value: EnumType) -> EnumType:
        return value

    def set_alternative(self, value: Alternative) -> None:
        del value

    def set_alternative_reply(self, value: Alternative) -> None:
        del value

    def get_alternative(self) -> Alternative:
        return AlternativeType(0, StructType(StringType("tok"), 99))

    def echo_alternative(self, value: Alternative) -> Alternative:
        return value

    def set_list(self, value: ListType[BuiltinString]) -> None:
        del value

    def set_list_reply(self, value: ListType[BuiltinString]) -> None:
        del value

    def get_list(self) -> ListType[BuiltinString]:
        return ListType([StringType("a"), StringType("b")])

    def echo_list(self, value: ListType[BuiltinString]) -> ListType[BuiltinString]:
        return value

    def set_list_struct(self, value: ListType[StructType]) -> None:
        del value

    def set_list_struct_reply(self, value: ListType[StructType]) -> None:
        del value

    def get_list_struct(self) -> ListType[StructType]:
        return ListType([StructType(StringType("t"), 3)])

    def echo_list_struct(self, value: ListType[StructType]) -> ListType[StructType]:
        return value

    def set_map(self, value: MapType[BuiltinString, BuiltinI32]) -> None:
        del value

    def set_map_reply(self, value: MapType[BuiltinString, BuiltinI32]) -> None:
        del value

    def get_map(self) -> MapType[BuiltinString, BuiltinI32]:
        value = MapType()
        value.insert(StringType("k"), 7)
        return value

    def echo_map(self, value: MapType[BuiltinString, BuiltinI32]) -> MapType[BuiltinString, BuiltinI32]:
        return value

    def set_map_list_enum(self, value: MapType[BuiltinString, ListType[EnumType]]) -> None:
        del value

    def set_map_list_enum_reply(self, value: MapType[BuiltinString, ListType[EnumType]]) -> None:
        del value

    def get_map_list_enum(self) -> MapType[BuiltinString, ListType[EnumType]]:
        value = MapType()
        value.insert(StringType("s"), ListType([EnumType.Alpha, EnumType.Beta]))
        return value

    def echo_map_list_enum(self, value: MapType[BuiltinString, ListType[EnumType]]) -> MapType[BuiltinString, ListType[EnumType]]:
        return value

class ServerHandlers(InboundApi):
    def __init__(self) -> None:
        super().__init__()
        self._builtins = ServerBuiltins()
        self._user_defined = ServerUser()

    @property
    def builtins(self) -> ServerBuiltins:
        return self._builtins

    @property
    def user_defined(self) -> ServerUser:
        return self._user_defined
