# DO NOT EDIT - frpc generated file

from abc import ABC, abstractmethod

from .client_config import ErrorType, ListType, MapType, MessageBufferType, make_error_api_not_bound, make_error_buffer_busy, make_error_invalid_call_id, make_error_ok
from .client_connector import Connector
from .client_codec import Codec
from .client_types import StructType, Alternative, EnumType, BuiltinBool, BuiltinBytes, BuiltinF32, BuiltinF64, BuiltinI16, BuiltinI32, BuiltinI64, BuiltinI8, BuiltinString, BuiltinU16, BuiltinU32, BuiltinU64, BuiltinU8

class InboundApi(ABC):
    class Builtins(ABC):
        def __init__(self) -> None:
            pass

        @abstractmethod
        def empty(self) -> None:
            ...

        @abstractmethod
        def set_bool(self, value: BuiltinBool) -> None:
            ...

        @abstractmethod
        def set_bool_reply(self, value: BuiltinBool) -> None:
            ...

        @abstractmethod
        def get_bool(self) -> BuiltinBool:
            ...

        @abstractmethod
        def echo_bool(self, value: BuiltinBool) -> BuiltinBool:
            ...

        @abstractmethod
        def set_bytes(self, value: BuiltinBytes) -> None:
            ...

        @abstractmethod
        def set_bytes_reply(self, value: BuiltinBytes) -> None:
            ...

        @abstractmethod
        def get_bytes(self) -> BuiltinBytes:
            ...

        @abstractmethod
        def echo_bytes(self, value: BuiltinBytes) -> BuiltinBytes:
            ...

        @abstractmethod
        def set_f32(self, value: BuiltinF32) -> None:
            ...

        @abstractmethod
        def set_f32_reply(self, value: BuiltinF32) -> None:
            ...

        @abstractmethod
        def get_f32(self) -> BuiltinF32:
            ...

        @abstractmethod
        def echo_f32(self, value: BuiltinF32) -> BuiltinF32:
            ...

        @abstractmethod
        def set_f64(self, value: BuiltinF64) -> None:
            ...

        @abstractmethod
        def set_f64_reply(self, value: BuiltinF64) -> None:
            ...

        @abstractmethod
        def get_f64(self) -> BuiltinF64:
            ...

        @abstractmethod
        def echo_f64(self, value: BuiltinF64) -> BuiltinF64:
            ...

        @abstractmethod
        def set_i16(self, value: BuiltinI16) -> None:
            ...

        @abstractmethod
        def set_i16_reply(self, value: BuiltinI16) -> None:
            ...

        @abstractmethod
        def get_i16(self) -> BuiltinI16:
            ...

        @abstractmethod
        def echo_i16(self, value: BuiltinI16) -> BuiltinI16:
            ...

        @abstractmethod
        def set_i32(self, value: BuiltinI32) -> None:
            ...

        @abstractmethod
        def set_i32_reply(self, value: BuiltinI32) -> None:
            ...

        @abstractmethod
        def get_i32(self) -> BuiltinI32:
            ...

        @abstractmethod
        def echo_i32(self, value: BuiltinI32) -> BuiltinI32:
            ...

        @abstractmethod
        def set_i64(self, value: BuiltinI64) -> None:
            ...

        @abstractmethod
        def set_i64_reply(self, value: BuiltinI64) -> None:
            ...

        @abstractmethod
        def get_i64(self) -> BuiltinI64:
            ...

        @abstractmethod
        def echo_i64(self, value: BuiltinI64) -> BuiltinI64:
            ...

        @abstractmethod
        def set_i8(self, value: BuiltinI8) -> None:
            ...

        @abstractmethod
        def set_i8_reply(self, value: BuiltinI8) -> None:
            ...

        @abstractmethod
        def get_i8(self) -> BuiltinI8:
            ...

        @abstractmethod
        def echo_i8(self, value: BuiltinI8) -> BuiltinI8:
            ...

        @abstractmethod
        def set_string(self, value: BuiltinString) -> None:
            ...

        @abstractmethod
        def set_string_reply(self, value: BuiltinString) -> None:
            ...

        @abstractmethod
        def get_string(self) -> BuiltinString:
            ...

        @abstractmethod
        def echo_string(self, value: BuiltinString) -> BuiltinString:
            ...

        @abstractmethod
        def set_u16(self, value: BuiltinU16) -> None:
            ...

        @abstractmethod
        def set_u16_reply(self, value: BuiltinU16) -> None:
            ...

        @abstractmethod
        def get_u16(self) -> BuiltinU16:
            ...

        @abstractmethod
        def echo_u16(self, value: BuiltinU16) -> BuiltinU16:
            ...

        @abstractmethod
        def set_u32(self, value: BuiltinU32) -> None:
            ...

        @abstractmethod
        def set_u32_reply(self, value: BuiltinU32) -> None:
            ...

        @abstractmethod
        def get_u32(self) -> BuiltinU32:
            ...

        @abstractmethod
        def echo_u32(self, value: BuiltinU32) -> BuiltinU32:
            ...

        @abstractmethod
        def set_u64(self, value: BuiltinU64) -> None:
            ...

        @abstractmethod
        def set_u64_reply(self, value: BuiltinU64) -> None:
            ...

        @abstractmethod
        def get_u64(self) -> BuiltinU64:
            ...

        @abstractmethod
        def echo_u64(self, value: BuiltinU64) -> BuiltinU64:
            ...

        @abstractmethod
        def set_u8(self, value: BuiltinU8) -> None:
            ...

        @abstractmethod
        def set_u8_reply(self, value: BuiltinU8) -> None:
            ...

        @abstractmethod
        def get_u8(self) -> BuiltinU8:
            ...

        @abstractmethod
        def echo_u8(self, value: BuiltinU8) -> BuiltinU8:
            ...

    class UserDefined(ABC):
        def __init__(self) -> None:
            pass

        @abstractmethod
        def set_struct(self, value: StructType) -> None:
            ...

        @abstractmethod
        def set_struct_reply(self, value: StructType) -> None:
            ...

        @abstractmethod
        def get_struct(self) -> StructType:
            ...

        @abstractmethod
        def echo_struct(self, value: StructType) -> StructType:
            ...

        @abstractmethod
        def set_enum(self, value: EnumType) -> None:
            ...

        @abstractmethod
        def set_enum_reply(self, value: EnumType) -> None:
            ...

        @abstractmethod
        def get_enum(self) -> EnumType:
            ...

        @abstractmethod
        def echo_enum(self, value: EnumType) -> EnumType:
            ...

        @abstractmethod
        def set_alternative(self, value: Alternative) -> None:
            ...

        @abstractmethod
        def set_alternative_reply(self, value: Alternative) -> None:
            ...

        @abstractmethod
        def get_alternative(self) -> Alternative:
            ...

        @abstractmethod
        def echo_alternative(self, value: Alternative) -> Alternative:
            ...

        @abstractmethod
        def set_list(self, value: ListType[BuiltinString]) -> None:
            ...

        @abstractmethod
        def set_list_reply(self, value: ListType[BuiltinString]) -> None:
            ...

        @abstractmethod
        def get_list(self) -> ListType[BuiltinString]:
            ...

        @abstractmethod
        def echo_list(self, value: ListType[BuiltinString]) -> ListType[BuiltinString]:
            ...

        @abstractmethod
        def set_list_struct(self, value: ListType[StructType]) -> None:
            ...

        @abstractmethod
        def set_list_struct_reply(self, value: ListType[StructType]) -> None:
            ...

        @abstractmethod
        def get_list_struct(self) -> ListType[StructType]:
            ...

        @abstractmethod
        def echo_list_struct(self, value: ListType[StructType]) -> ListType[StructType]:
            ...

        @abstractmethod
        def set_map(self, value: MapType[BuiltinString, BuiltinI32]) -> None:
            ...

        @abstractmethod
        def set_map_reply(self, value: MapType[BuiltinString, BuiltinI32]) -> None:
            ...

        @abstractmethod
        def get_map(self) -> MapType[BuiltinString, BuiltinI32]:
            ...

        @abstractmethod
        def echo_map(self, value: MapType[BuiltinString, BuiltinI32]) -> MapType[BuiltinString, BuiltinI32]:
            ...

        @abstractmethod
        def set_map_list_enum(self, value: MapType[BuiltinString, ListType[EnumType]]) -> None:
            ...

        @abstractmethod
        def set_map_list_enum_reply(self, value: MapType[BuiltinString, ListType[EnumType]]) -> None:
            ...

        @abstractmethod
        def get_map_list_enum(self) -> MapType[BuiltinString, ListType[EnumType]]:
            ...

        @abstractmethod
        def echo_map_list_enum(self, value: MapType[BuiltinString, ListType[EnumType]]) -> MapType[BuiltinString, ListType[EnumType]]:
            ...

    def __init__(self) -> None:
        self._connector: Connector | None = None

    @property
    @abstractmethod
    def builtins(self) -> Builtins:
        ...

    @property
    @abstractmethod
    def user_defined(self) -> UserDefined:
        ...

    def _frpc_internal_receive_builtins_empty(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        self.builtins.empty()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x334e)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x334e)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_bool(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_bool(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_bool(buffer)

        self.builtins.set_bool(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_bool_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_bool(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_bool(buffer)

        self.builtins.set_bool_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb803)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xb803)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_bool(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_bool()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x7bc8)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_bool(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x7bc8)
        Codec.encode_frpc_bool(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_bool(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_bool(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_bool(buffer)

        reply = self.builtins.echo_bool(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x64e1)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_bool(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x64e1)
        Codec.encode_frpc_bool(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_bytes(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_bytes(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_bytes(buffer)

        self.builtins.set_bytes(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_bytes_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_bytes(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_bytes(buffer)

        self.builtins.set_bytes_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x18cc)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x18cc)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_bytes(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_bytes()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xede3)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_bytes(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xede3)
        Codec.encode_frpc_bytes(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_bytes(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_bytes(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_bytes(buffer)

        reply = self.builtins.echo_bytes(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x8598)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_bytes(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x8598)
        Codec.encode_frpc_bytes(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_f32(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_f32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_f32(buffer)

        self.builtins.set_f32(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_f32_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_f32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_f32(buffer)

        self.builtins.set_f32_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x16ec)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x16ec)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_f32(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_f32()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x8dbb)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_f32(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x8dbb)
        Codec.encode_frpc_f32(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_f32(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_f32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_f32(buffer)

        reply = self.builtins.echo_f32(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x2c70)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_f32(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x2c70)
        Codec.encode_frpc_f32(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_f64(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_f64(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_f64(buffer)

        self.builtins.set_f64(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_f64_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_f64(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_f64(buffer)

        self.builtins.set_f64_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xf0b3)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xf0b3)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_f64(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_f64()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xa090)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_f64(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xa090)
        Codec.encode_frpc_f64(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_f64(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_f64(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_f64(buffer)

        reply = self.builtins.echo_f64(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xf9e7)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_f64(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xf9e7)
        Codec.encode_frpc_f64(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_i16(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i16(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i16(buffer)

        self.builtins.set_i16(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_i16_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i16(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i16(buffer)

        self.builtins.set_i16_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x1993)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x1993)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_i16(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_i16()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xc700)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_i16(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xc700)
        Codec.encode_frpc_i16(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_i16(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i16(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i16(buffer)

        reply = self.builtins.echo_i16(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x9707)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_i16(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x9707)
        Codec.encode_frpc_i16(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_i32(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i32(buffer)

        self.builtins.set_i32(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_i32_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i32(buffer)

        self.builtins.set_i32_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x4b49)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x4b49)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_i32(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_i32()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x7b06)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_i32(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x7b06)
        Codec.encode_frpc_i32(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_i32(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i32(buffer)

        reply = self.builtins.echo_i32(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x93b9)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_i32(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x93b9)
        Codec.encode_frpc_i32(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_i64(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i64(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i64(buffer)

        self.builtins.set_i64(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_i64_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i64(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i64(buffer)

        self.builtins.set_i64_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xeb42)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xeb42)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_i64(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_i64()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x1701)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_i64(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x1701)
        Codec.encode_frpc_i64(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_i64(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i64(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i64(buffer)

        reply = self.builtins.echo_i64(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x0a3a)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_i64(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x0a3a)
        Codec.encode_frpc_i64(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_i8(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i8(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i8(buffer)

        self.builtins.set_i8(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_i8_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i8(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i8(buffer)

        self.builtins.set_i8_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x89aa)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x89aa)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_i8(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_i8()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xac81)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_i8(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xac81)
        Codec.encode_frpc_i8(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_i8(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i8(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_i8(buffer)

        reply = self.builtins.echo_i8(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x9420)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_i8(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x9420)
        Codec.encode_frpc_i8(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_string(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_string(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_string(buffer)

        self.builtins.set_string(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_string_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_string(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_string(buffer)

        self.builtins.set_string_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x04e2)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x04e2)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_string(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_string()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xf5a1)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_string(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xf5a1)
        Codec.encode_frpc_string(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_string(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_string(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_string(buffer)

        reply = self.builtins.echo_string(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb55c)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_string(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xb55c)
        Codec.encode_frpc_string(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_u16(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u16(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u16(buffer)

        self.builtins.set_u16(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_u16_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u16(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u16(buffer)

        self.builtins.set_u16_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x9b0f)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x9b0f)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_u16(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_u16()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xaa8c)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xaa8c)
        Codec.encode_frpc_u16(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_u16(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u16(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u16(buffer)

        reply = self.builtins.echo_u16(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xe593)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xe593)
        Codec.encode_frpc_u16(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_u32(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u32(buffer)

        self.builtins.set_u32(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_u32_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u32(buffer)

        self.builtins.set_u32_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xa23d)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xa23d)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_u32(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_u32()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x875a)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u32(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x875a)
        Codec.encode_frpc_u32(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_u32(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u32(buffer)

        reply = self.builtins.echo_u32(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x4cbd)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u32(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x4cbd)
        Codec.encode_frpc_u32(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_u64(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u64(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u64(buffer)

        self.builtins.set_u64(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_u64_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u64(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u64(buffer)

        self.builtins.set_u64_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xba96)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xba96)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_u64(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_u64()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x3e25)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u64(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x3e25)
        Codec.encode_frpc_u64(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_u64(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u64(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u64(buffer)

        reply = self.builtins.echo_u64(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xd2be)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u64(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xd2be)
        Codec.encode_frpc_u64(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_u8(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u8(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u8(buffer)

        self.builtins.set_u8(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_builtins_set_u8_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u8(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u8(buffer)

        self.builtins.set_u8_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xa9d6)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xa9d6)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_get_u8(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.builtins.get_u8()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x7cbd)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u8(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x7cbd)
        Codec.encode_frpc_u8(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_builtins_echo_u8(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u8(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_u8(buffer)

        reply = self.builtins.echo_u8(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xcd4c)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u8(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xcd4c)
        Codec.encode_frpc_u8(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_struct(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_struct_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_struct_type(buffer)

        self.user_defined.set_struct(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_struct_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_struct_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_struct_type(buffer)

        self.user_defined.set_struct_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb1c5)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xb1c5)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_get_struct(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.user_defined.get_struct()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x87c2)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_struct_type(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x87c2)
        Codec.encode_frpc_struct_type(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_echo_struct(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_struct_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_struct_type(buffer)

        reply = self.user_defined.echo_struct(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x3abd)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_struct_type(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x3abd)
        Codec.encode_frpc_struct_type(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_enum(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_enum_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_enum_type(buffer)

        self.user_defined.set_enum(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_enum_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_enum_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_enum_type(buffer)

        self.user_defined.set_enum_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x03bd)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x03bd)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_get_enum(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.user_defined.get_enum()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x9cb2)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_enum_type(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x9cb2)
        Codec.encode_frpc_enum_type(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_echo_enum(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_enum_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_enum_type(buffer)

        reply = self.user_defined.echo_enum(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x4c49)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_enum_type(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x4c49)
        Codec.encode_frpc_enum_type(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_alternative(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_alternative(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_alternative(buffer)

        self.user_defined.set_alternative(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_alternative_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_alternative(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_alternative(buffer)

        self.user_defined.set_alternative_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x6749)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x6749)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_get_alternative(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.user_defined.get_alternative()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xcb46)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_alternative(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xcb46)
        Codec.encode_frpc_alternative(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_echo_alternative(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_alternative(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_alternative(buffer)

        reply = self.user_defined.echo_alternative(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x8bff)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_alternative(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x8bff)
        Codec.encode_frpc_alternative(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_list(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_list_frpc_string(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_list_frpc_string(buffer)

        self.user_defined.set_list(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_list_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_list_frpc_string(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_list_frpc_string(buffer)

        self.user_defined.set_list_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x5a6c)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x5a6c)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_get_list(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.user_defined.get_list()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x00c3)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_list_frpc_string(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x00c3)
        Codec.encode_frpc_list_frpc_string(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_echo_list(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_list_frpc_string(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_list_frpc_string(buffer)

        reply = self.user_defined.echo_list(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xab94)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_list_frpc_string(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xab94)
        Codec.encode_frpc_list_frpc_string(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_list_struct(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_list_frpc_struct_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_list_frpc_struct_type(buffer)

        self.user_defined.set_list_struct(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_list_struct_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_list_frpc_struct_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_list_frpc_struct_type(buffer)

        self.user_defined.set_list_struct_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb5f6)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xb5f6)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_get_list_struct(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.user_defined.get_list_struct()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x1245)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_list_frpc_struct_type(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x1245)
        Codec.encode_frpc_list_frpc_struct_type(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_echo_list_struct(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_list_frpc_struct_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_list_frpc_struct_type(buffer)

        reply = self.user_defined.echo_list_struct(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x96f4)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_list_frpc_struct_type(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x96f4)
        Codec.encode_frpc_list_frpc_struct_type(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_map(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_map_frpc_string_frpc_i32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_map_frpc_string_frpc_i32(buffer)

        self.user_defined.set_map(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_map_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_map_frpc_string_frpc_i32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_map_frpc_string_frpc_i32(buffer)

        self.user_defined.set_map_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x6934)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x6934)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_get_map(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.user_defined.get_map()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xbd0b)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_map_frpc_string_frpc_i32(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0xbd0b)
        Codec.encode_frpc_map_frpc_string_frpc_i32(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_echo_map(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_map_frpc_string_frpc_i32(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_map_frpc_string_frpc_i32(buffer)

        reply = self.user_defined.echo_map(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x71b2)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_map_frpc_string_frpc_i32(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x71b2)
        Codec.encode_frpc_map_frpc_string_frpc_i32(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_map_list_enum(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del correlation

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(buffer)

        self.user_defined.set_map_list_enum(value)
        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_receive_user_defined_set_map_list_enum_reply(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(buffer)

        self.user_defined.set_map_list_enum_reply(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x321f)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x321f)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_get_map_list_enum(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        reply = self.user_defined.get_map_list_enum()

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x094c)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x094c)
        Codec.encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def _frpc_internal_receive_user_defined_echo_map_list_enum(self, correlation: int, buffer: MessageBufferType.ConstViewType) -> ErrorType:

        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(check_buffer)
        if err != make_error_ok():
            return err
        value = Codec.decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(buffer)

        reply = self.user_defined.echo_map_list_enum(value)

        connector = self._connector
        assert connector is not None
        connector.release_message_buffer()
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            return make_error_buffer_busy()
        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x3ddd)
        if err != make_error_ok():
            return err
        err, body_probe = Codec.check_encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(message_buffer, body_probe, reply)
        if err != make_error_ok():
            return err

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            return err

        out_buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(out_buffer, body_len)
        Codec.encode_frpc_u16(out_buffer, correlation)
        Codec.encode_frpc_u16(out_buffer, 0x3ddd)
        Codec.encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(out_buffer, reply)

        err = connector.flush_message_buffer(out_buffer)
        if err != make_error_ok():
            return err
        return make_error_ok()

    def frpc_attach(self, connector: Connector) -> None:
        self._connector = connector

    def frpc_on_package(self, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        connector = self._connector
        if connector is None:
            return make_error_api_not_bound()
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u16(check_buffer)
        if err != make_error_ok():
            return err
        err = Codec.check_decode_frpc_u16(check_buffer)
        if err != make_error_ok():
            return err
        correlation = Codec.decode_frpc_u16(buffer)
        call_id = Codec.decode_frpc_u16(buffer)

        match call_id:
            case 0x334e:
                return self._frpc_internal_receive_builtins_empty(correlation, buffer)
            case 0x80ec:
                return self._frpc_internal_receive_builtins_set_bool(correlation, buffer)
            case 0xb803:
                return self._frpc_internal_receive_builtins_set_bool_reply(correlation, buffer)
            case 0x7bc8:
                return self._frpc_internal_receive_builtins_get_bool(correlation, buffer)
            case 0x64e1:
                return self._frpc_internal_receive_builtins_echo_bool(correlation, buffer)
            case 0x2777:
                return self._frpc_internal_receive_builtins_set_bytes(correlation, buffer)
            case 0x18cc:
                return self._frpc_internal_receive_builtins_set_bytes_reply(correlation, buffer)
            case 0xede3:
                return self._frpc_internal_receive_builtins_get_bytes(correlation, buffer)
            case 0x8598:
                return self._frpc_internal_receive_builtins_echo_bytes(correlation, buffer)
            case 0x5857:
                return self._frpc_internal_receive_builtins_set_f32(correlation, buffer)
            case 0x16ec:
                return self._frpc_internal_receive_builtins_set_f32_reply(correlation, buffer)
            case 0x8dbb:
                return self._frpc_internal_receive_builtins_get_f32(correlation, buffer)
            case 0x2c70:
                return self._frpc_internal_receive_builtins_echo_f32(correlation, buffer)
            case 0x95dc:
                return self._frpc_internal_receive_builtins_set_f64(correlation, buffer)
            case 0xf0b3:
                return self._frpc_internal_receive_builtins_set_f64_reply(correlation, buffer)
            case 0xa090:
                return self._frpc_internal_receive_builtins_get_f64(correlation, buffer)
            case 0xf9e7:
                return self._frpc_internal_receive_builtins_echo_f64(correlation, buffer)
            case 0xebfc:
                return self._frpc_internal_receive_builtins_set_i16(correlation, buffer)
            case 0x1993:
                return self._frpc_internal_receive_builtins_set_i16_reply(correlation, buffer)
            case 0xc700:
                return self._frpc_internal_receive_builtins_get_i16(correlation, buffer)
            case 0x9707:
                return self._frpc_internal_receive_builtins_echo_i16(correlation, buffer)
            case 0xef4a:
                return self._frpc_internal_receive_builtins_set_i32(correlation, buffer)
            case 0x4b49:
                return self._frpc_internal_receive_builtins_set_i32_reply(correlation, buffer)
            case 0x7b06:
                return self._frpc_internal_receive_builtins_get_i32(correlation, buffer)
            case 0x93b9:
                return self._frpc_internal_receive_builtins_echo_i32(correlation, buffer)
            case 0x7f95:
                return self._frpc_internal_receive_builtins_set_i64(correlation, buffer)
            case 0xeb42:
                return self._frpc_internal_receive_builtins_set_i64_reply(correlation, buffer)
            case 0x1701:
                return self._frpc_internal_receive_builtins_get_i64(correlation, buffer)
            case 0x0a3a:
                return self._frpc_internal_receive_builtins_echo_i64(correlation, buffer)
            case 0x1d6d:
                return self._frpc_internal_receive_builtins_set_i8(correlation, buffer)
            case 0x89aa:
                return self._frpc_internal_receive_builtins_set_i8_reply(correlation, buffer)
            case 0xac81:
                return self._frpc_internal_receive_builtins_get_i8(correlation, buffer)
            case 0x9420:
                return self._frpc_internal_receive_builtins_echo_i8(correlation, buffer)
            case 0xf875:
                return self._frpc_internal_receive_builtins_set_string(correlation, buffer)
            case 0x04e2:
                return self._frpc_internal_receive_builtins_set_string_reply(correlation, buffer)
            case 0xf5a1:
                return self._frpc_internal_receive_builtins_get_string(correlation, buffer)
            case 0xb55c:
                return self._frpc_internal_receive_builtins_echo_string(correlation, buffer)
            case 0xd590:
                return self._frpc_internal_receive_builtins_set_u16(correlation, buffer)
            case 0x9b0f:
                return self._frpc_internal_receive_builtins_set_u16_reply(correlation, buffer)
            case 0xaa8c:
                return self._frpc_internal_receive_builtins_get_u16(correlation, buffer)
            case 0xe593:
                return self._frpc_internal_receive_builtins_echo_u16(correlation, buffer)
            case 0xb016:
                return self._frpc_internal_receive_builtins_set_u32(correlation, buffer)
            case 0xa23d:
                return self._frpc_internal_receive_builtins_set_u32_reply(correlation, buffer)
            case 0x875a:
                return self._frpc_internal_receive_builtins_get_u32(correlation, buffer)
            case 0x4cbd:
                return self._frpc_internal_receive_builtins_echo_u32(correlation, buffer)
            case 0x4c11:
                return self._frpc_internal_receive_builtins_set_u64(correlation, buffer)
            case 0xba96:
                return self._frpc_internal_receive_builtins_set_u64_reply(correlation, buffer)
            case 0x3e25:
                return self._frpc_internal_receive_builtins_get_u64(correlation, buffer)
            case 0xd2be:
                return self._frpc_internal_receive_builtins_echo_u64(correlation, buffer)
            case 0x7b51:
                return self._frpc_internal_receive_builtins_set_u8(correlation, buffer)
            case 0xa9d6:
                return self._frpc_internal_receive_builtins_set_u8_reply(correlation, buffer)
            case 0x7cbd:
                return self._frpc_internal_receive_builtins_get_u8(correlation, buffer)
            case 0xcd4c:
                return self._frpc_internal_receive_builtins_echo_u8(correlation, buffer)
            case 0xb62e:
                return self._frpc_internal_receive_user_defined_set_struct(correlation, buffer)
            case 0xb1c5:
                return self._frpc_internal_receive_user_defined_set_struct_reply(correlation, buffer)
            case 0x87c2:
                return self._frpc_internal_receive_user_defined_get_struct(correlation, buffer)
            case 0x3abd:
                return self._frpc_internal_receive_user_defined_echo_struct(correlation, buffer)
            case 0x1d96:
                return self._frpc_internal_receive_user_defined_set_enum(correlation, buffer)
            case 0x03bd:
                return self._frpc_internal_receive_user_defined_set_enum_reply(correlation, buffer)
            case 0x9cb2:
                return self._frpc_internal_receive_user_defined_get_enum(correlation, buffer)
            case 0x4c49:
                return self._frpc_internal_receive_user_defined_echo_enum(correlation, buffer)
            case 0xeb4a:
                return self._frpc_internal_receive_user_defined_set_alternative(correlation, buffer)
            case 0x6749:
                return self._frpc_internal_receive_user_defined_set_alternative_reply(correlation, buffer)
            case 0xcb46:
                return self._frpc_internal_receive_user_defined_get_alternative(correlation, buffer)
            case 0x8bff:
                return self._frpc_internal_receive_user_defined_echo_alternative(correlation, buffer)
            case 0xb7d7:
                return self._frpc_internal_receive_user_defined_set_list(correlation, buffer)
            case 0x5a6c:
                return self._frpc_internal_receive_user_defined_set_list_reply(correlation, buffer)
            case 0x00c3:
                return self._frpc_internal_receive_user_defined_get_list(correlation, buffer)
            case 0xab94:
                return self._frpc_internal_receive_user_defined_echo_list(correlation, buffer)
            case 0x7cb1:
                return self._frpc_internal_receive_user_defined_set_list_struct(correlation, buffer)
            case 0xb5f6:
                return self._frpc_internal_receive_user_defined_set_list_struct_reply(correlation, buffer)
            case 0x1245:
                return self._frpc_internal_receive_user_defined_get_list_struct(correlation, buffer)
            case 0x96f4:
                return self._frpc_internal_receive_user_defined_echo_list_struct(correlation, buffer)
            case 0xe6ef:
                return self._frpc_internal_receive_user_defined_set_map(correlation, buffer)
            case 0x6934:
                return self._frpc_internal_receive_user_defined_set_map_reply(correlation, buffer)
            case 0xbd0b:
                return self._frpc_internal_receive_user_defined_get_map(correlation, buffer)
            case 0x71b2:
                return self._frpc_internal_receive_user_defined_echo_map(correlation, buffer)
            case 0x4f60:
                return self._frpc_internal_receive_user_defined_set_map_list_enum(correlation, buffer)
            case 0x321f:
                return self._frpc_internal_receive_user_defined_set_map_list_enum_reply(correlation, buffer)
            case 0x094c:
                return self._frpc_internal_receive_user_defined_get_map_list_enum(correlation, buffer)
            case 0x3ddd:
                return self._frpc_internal_receive_user_defined_echo_map_list_enum(correlation, buffer)
            case _:
                return make_error_invalid_call_id()

