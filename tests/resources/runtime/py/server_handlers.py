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
from .server_config import make_alternative
from .server_inbound_api import InboundApi, InboundApiNative


class ServerBuiltins(InboundApi.BuiltinsNative):
    def __init__(self) -> None:
        super().__init__()
        self.last_u16 = 0

    async def empty(self) -> None:
        return None

    async def set_bool(self, value: BuiltinBool) -> None:
        del value

    async def set_bool_reply(self, value: BuiltinBool) -> None:
        del value

    async def get_bool(self) -> BuiltinBool:
        return True

    async def echo_bool(self, value: BuiltinBool) -> BuiltinBool:
        return value

    async def set_bytes(self, value: BuiltinBytes) -> None:
        del value

    async def set_bytes_reply(self, value: BuiltinBytes) -> None:
        del value

    async def get_bytes(self) -> BuiltinBytes:
        return b"\x01\x02\x03"

    async def echo_bytes(self, value: BuiltinBytes) -> BuiltinBytes:
        return value

    async def set_f32(self, value: BuiltinF32) -> None:
        del value

    async def set_f32_reply(self, value: BuiltinF32) -> None:
        del value

    async def get_f32(self) -> BuiltinF32:
        return 1.5

    async def echo_f32(self, value: BuiltinF32) -> BuiltinF32:
        return value

    async def set_f64(self, value: BuiltinF64) -> None:
        del value

    async def set_f64_reply(self, value: BuiltinF64) -> None:
        del value

    async def get_f64(self) -> BuiltinF64:
        return 2.5

    async def echo_f64(self, value: BuiltinF64) -> BuiltinF64:
        return value

    async def set_i16(self, value: BuiltinI16) -> None:
        del value

    async def set_i16_reply(self, value: BuiltinI16) -> None:
        del value

    async def get_i16(self) -> BuiltinI16:
        return -16

    async def echo_i16(self, value: BuiltinI16) -> BuiltinI16:
        return value

    async def set_i32(self, value: BuiltinI32) -> None:
        del value

    async def set_i32_reply(self, value: BuiltinI32) -> None:
        del value

    async def get_i32(self) -> BuiltinI32:
        return -32

    async def echo_i32(self, value: BuiltinI32) -> BuiltinI32:
        return value

    async def set_i64(self, value: BuiltinI64) -> None:
        del value

    async def set_i64_reply(self, value: BuiltinI64) -> None:
        del value

    async def get_i64(self) -> BuiltinI64:
        return -64

    async def echo_i64(self, value: BuiltinI64) -> BuiltinI64:
        return value

    async def set_i8(self, value: BuiltinI8) -> None:
        del value

    async def set_i8_reply(self, value: BuiltinI8) -> None:
        del value

    async def get_i8(self) -> BuiltinI8:
        return -8

    async def echo_i8(self, value: BuiltinI8) -> BuiltinI8:
        return value

    async def set_string(self, value: BuiltinString) -> None:
        del value

    async def set_string_reply(self, value: BuiltinString) -> None:
        del value

    async def get_string(self) -> BuiltinString:
        return "hello"

    async def echo_string(self, value: BuiltinString) -> BuiltinString:
        return value

    async def set_u16(self, value: BuiltinU16) -> None:
        self.last_u16 = value

    async def set_u16_reply(self, value: BuiltinU16) -> None:
        self.last_u16 = value

    async def get_u16(self) -> BuiltinU16:
        return 42

    async def echo_u16(self, value: BuiltinU16) -> BuiltinU16:
        return value

    async def set_u32(self, value: BuiltinU32) -> None:
        del value

    async def set_u32_reply(self, value: BuiltinU32) -> None:
        del value

    async def get_u32(self) -> BuiltinU32:
        return 32

    async def echo_u32(self, value: BuiltinU32) -> BuiltinU32:
        return value

    async def set_u64(self, value: BuiltinU64) -> None:
        del value

    async def set_u64_reply(self, value: BuiltinU64) -> None:
        del value

    async def get_u64(self) -> BuiltinU64:
        return 64

    async def echo_u64(self, value: BuiltinU64) -> BuiltinU64:
        return value

    async def set_u8(self, value: BuiltinU8) -> None:
        del value

    async def set_u8_reply(self, value: BuiltinU8) -> None:
        del value

    async def get_u8(self) -> BuiltinU8:
        return 8

    async def echo_u8(self, value: BuiltinU8) -> BuiltinU8:
        return value


class ServerUser(InboundApi.UserDefinedNative):
    async def set_struct(self, value: StructType) -> None:
        del value

    async def set_struct_reply(self, value: StructType) -> None:
        del value

    async def get_struct(self) -> StructType:
        return StructType("tok", 99)

    async def echo_struct(self, value: StructType) -> StructType:
        return value

    async def set_enum(self, value: EnumType) -> None:
        del value

    async def set_enum_reply(self, value: EnumType) -> None:
        del value

    async def get_enum(self) -> EnumType:
        return EnumType.Alpha

    async def echo_enum(self, value: EnumType) -> EnumType:
        return value

    async def set_alternative(self, value: Alternative) -> None:
        del value

    async def set_alternative_reply(self, value: Alternative) -> None:
        del value

    async def get_alternative(self) -> Alternative:
        return make_alternative(0, StructType("tok", 99))

    async def echo_alternative(self, value: Alternative) -> Alternative:
        return value

    async def set_list(self, value: list[BuiltinString]) -> None:
        del value

    async def set_list_reply(self, value: list[BuiltinString]) -> None:
        del value

    async def get_list(self) -> list[BuiltinString]:
        return ["a", "b"]

    async def echo_list(self, value: list[BuiltinString]) -> list[BuiltinString]:
        return value

    async def set_list_struct(self, value: list[StructType]) -> None:
        del value

    async def set_list_struct_reply(self, value: list[StructType]) -> None:
        del value

    async def get_list_struct(self) -> list[StructType]:
        return [StructType("t", 3)]

    async def echo_list_struct(self, value: list[StructType]) -> list[StructType]:
        return value

    async def set_map(self, value: dict[BuiltinString, BuiltinI32]) -> None:
        del value

    async def set_map_reply(self, value: dict[BuiltinString, BuiltinI32]) -> None:
        del value

    async def get_map(self) -> dict[BuiltinString, BuiltinI32]:
        return {"k": 7}

    async def echo_map(self, value: dict[BuiltinString, BuiltinI32]) -> dict[BuiltinString, BuiltinI32]:
        return value

    async def set_map_list_enum(self, value: dict[BuiltinString, list[EnumType]]) -> None:
        del value

    async def set_map_list_enum_reply(self, value: dict[BuiltinString, list[EnumType]]) -> None:
        del value

    async def get_map_list_enum(self) -> dict[BuiltinString, list[EnumType]]:
        return {"s": [EnumType.Alpha, EnumType.Beta]}

    async def echo_map_list_enum(self, value: dict[BuiltinString, list[EnumType]]) -> dict[BuiltinString, list[EnumType]]:
        return value

    async def set_set(self, value: set[BuiltinString]) -> None:
        del value

    async def set_set_reply(self, value: set[BuiltinString]) -> None:
        del value

    async def get_set(self) -> set[BuiltinString]:
        return {"a", "b"}

    async def echo_set(self, value: set[BuiltinString]) -> set[BuiltinString]:
        return value


class ServerHandlers(InboundApiNative):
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
