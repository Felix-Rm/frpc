# DO NOT EDIT - frpc generated file

from .client_config import ActiveCallBufferType, ErrorType, ListType, MapType, MessageBufferType, ResultParts, ResultSinkType, make_error_api_not_bound, make_error_buffer_busy, make_error_invalid_call_id, make_error_no_pending_message_slot, make_error_ok, make_result
from .client_connector import Connector
from .client_codec import Codec
from .client_types import StructType, Alternative, EnumType, BuiltinBool, BuiltinBytes, BuiltinF32, BuiltinF64, BuiltinI16, BuiltinI32, BuiltinI64, BuiltinI8, BuiltinString, BuiltinU16, BuiltinU32, BuiltinU64, BuiltinU8

class OutboundApi:
    class Builtins:
        def __init__(self, root: OutboundApi) -> None:
            self._root = root

        def empty(self) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_empty()

        def set_bool(self, value: BuiltinBool) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_bool(value)

        def set_bool_reply(self, value: BuiltinBool) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_bool_reply(value)

        def get_bool(self) -> ResultSinkType[BuiltinBool]:
            return self._root._frpc_internal_send_builtins_get_bool()

        def echo_bool(self, value: BuiltinBool) -> ResultSinkType[BuiltinBool]:
            return self._root._frpc_internal_send_builtins_echo_bool(value)

        def set_bytes(self, value: BuiltinBytes) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_bytes(value)

        def set_bytes_reply(self, value: BuiltinBytes) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_bytes_reply(value)

        def get_bytes(self) -> ResultSinkType[BuiltinBytes]:
            return self._root._frpc_internal_send_builtins_get_bytes()

        def echo_bytes(self, value: BuiltinBytes) -> ResultSinkType[BuiltinBytes]:
            return self._root._frpc_internal_send_builtins_echo_bytes(value)

        def set_f32(self, value: BuiltinF32) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_f32(value)

        def set_f32_reply(self, value: BuiltinF32) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_f32_reply(value)

        def get_f32(self) -> ResultSinkType[BuiltinF32]:
            return self._root._frpc_internal_send_builtins_get_f32()

        def echo_f32(self, value: BuiltinF32) -> ResultSinkType[BuiltinF32]:
            return self._root._frpc_internal_send_builtins_echo_f32(value)

        def set_f64(self, value: BuiltinF64) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_f64(value)

        def set_f64_reply(self, value: BuiltinF64) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_f64_reply(value)

        def get_f64(self) -> ResultSinkType[BuiltinF64]:
            return self._root._frpc_internal_send_builtins_get_f64()

        def echo_f64(self, value: BuiltinF64) -> ResultSinkType[BuiltinF64]:
            return self._root._frpc_internal_send_builtins_echo_f64(value)

        def set_i16(self, value: BuiltinI16) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_i16(value)

        def set_i16_reply(self, value: BuiltinI16) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_i16_reply(value)

        def get_i16(self) -> ResultSinkType[BuiltinI16]:
            return self._root._frpc_internal_send_builtins_get_i16()

        def echo_i16(self, value: BuiltinI16) -> ResultSinkType[BuiltinI16]:
            return self._root._frpc_internal_send_builtins_echo_i16(value)

        def set_i32(self, value: BuiltinI32) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_i32(value)

        def set_i32_reply(self, value: BuiltinI32) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_i32_reply(value)

        def get_i32(self) -> ResultSinkType[BuiltinI32]:
            return self._root._frpc_internal_send_builtins_get_i32()

        def echo_i32(self, value: BuiltinI32) -> ResultSinkType[BuiltinI32]:
            return self._root._frpc_internal_send_builtins_echo_i32(value)

        def set_i64(self, value: BuiltinI64) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_i64(value)

        def set_i64_reply(self, value: BuiltinI64) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_i64_reply(value)

        def get_i64(self) -> ResultSinkType[BuiltinI64]:
            return self._root._frpc_internal_send_builtins_get_i64()

        def echo_i64(self, value: BuiltinI64) -> ResultSinkType[BuiltinI64]:
            return self._root._frpc_internal_send_builtins_echo_i64(value)

        def set_i8(self, value: BuiltinI8) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_i8(value)

        def set_i8_reply(self, value: BuiltinI8) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_i8_reply(value)

        def get_i8(self) -> ResultSinkType[BuiltinI8]:
            return self._root._frpc_internal_send_builtins_get_i8()

        def echo_i8(self, value: BuiltinI8) -> ResultSinkType[BuiltinI8]:
            return self._root._frpc_internal_send_builtins_echo_i8(value)

        def set_string(self, value: BuiltinString) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_string(value)

        def set_string_reply(self, value: BuiltinString) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_string_reply(value)

        def get_string(self) -> ResultSinkType[BuiltinString]:
            return self._root._frpc_internal_send_builtins_get_string()

        def echo_string(self, value: BuiltinString) -> ResultSinkType[BuiltinString]:
            return self._root._frpc_internal_send_builtins_echo_string(value)

        def set_u16(self, value: BuiltinU16) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_u16(value)

        def set_u16_reply(self, value: BuiltinU16) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_u16_reply(value)

        def get_u16(self) -> ResultSinkType[BuiltinU16]:
            return self._root._frpc_internal_send_builtins_get_u16()

        def echo_u16(self, value: BuiltinU16) -> ResultSinkType[BuiltinU16]:
            return self._root._frpc_internal_send_builtins_echo_u16(value)

        def set_u32(self, value: BuiltinU32) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_u32(value)

        def set_u32_reply(self, value: BuiltinU32) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_u32_reply(value)

        def get_u32(self) -> ResultSinkType[BuiltinU32]:
            return self._root._frpc_internal_send_builtins_get_u32()

        def echo_u32(self, value: BuiltinU32) -> ResultSinkType[BuiltinU32]:
            return self._root._frpc_internal_send_builtins_echo_u32(value)

        def set_u64(self, value: BuiltinU64) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_u64(value)

        def set_u64_reply(self, value: BuiltinU64) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_u64_reply(value)

        def get_u64(self) -> ResultSinkType[BuiltinU64]:
            return self._root._frpc_internal_send_builtins_get_u64()

        def echo_u64(self, value: BuiltinU64) -> ResultSinkType[BuiltinU64]:
            return self._root._frpc_internal_send_builtins_echo_u64(value)

        def set_u8(self, value: BuiltinU8) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_u8(value)

        def set_u8_reply(self, value: BuiltinU8) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_builtins_set_u8_reply(value)

        def get_u8(self) -> ResultSinkType[BuiltinU8]:
            return self._root._frpc_internal_send_builtins_get_u8()

        def echo_u8(self, value: BuiltinU8) -> ResultSinkType[BuiltinU8]:
            return self._root._frpc_internal_send_builtins_echo_u8(value)

    class UserDefined:
        def __init__(self, root: OutboundApi) -> None:
            self._root = root

        def set_struct(self, value: StructType) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_struct(value)

        def set_struct_reply(self, value: StructType) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_struct_reply(value)

        def get_struct(self) -> ResultSinkType[StructType]:
            return self._root._frpc_internal_send_user_defined_get_struct()

        def echo_struct(self, value: StructType) -> ResultSinkType[StructType]:
            return self._root._frpc_internal_send_user_defined_echo_struct(value)

        def set_enum(self, value: EnumType) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_enum(value)

        def set_enum_reply(self, value: EnumType) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_enum_reply(value)

        def get_enum(self) -> ResultSinkType[EnumType]:
            return self._root._frpc_internal_send_user_defined_get_enum()

        def echo_enum(self, value: EnumType) -> ResultSinkType[EnumType]:
            return self._root._frpc_internal_send_user_defined_echo_enum(value)

        def set_alternative(self, value: Alternative) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_alternative(value)

        def set_alternative_reply(self, value: Alternative) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_alternative_reply(value)

        def get_alternative(self) -> ResultSinkType[Alternative]:
            return self._root._frpc_internal_send_user_defined_get_alternative()

        def echo_alternative(self, value: Alternative) -> ResultSinkType[Alternative]:
            return self._root._frpc_internal_send_user_defined_echo_alternative(value)

        def set_list(self, value: ListType[BuiltinString]) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_list(value)

        def set_list_reply(self, value: ListType[BuiltinString]) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_list_reply(value)

        def get_list(self) -> ResultSinkType[ListType[BuiltinString]]:
            return self._root._frpc_internal_send_user_defined_get_list()

        def echo_list(self, value: ListType[BuiltinString]) -> ResultSinkType[ListType[BuiltinString]]:
            return self._root._frpc_internal_send_user_defined_echo_list(value)

        def set_list_struct(self, value: ListType[StructType]) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_list_struct(value)

        def set_list_struct_reply(self, value: ListType[StructType]) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_list_struct_reply(value)

        def get_list_struct(self) -> ResultSinkType[ListType[StructType]]:
            return self._root._frpc_internal_send_user_defined_get_list_struct()

        def echo_list_struct(self, value: ListType[StructType]) -> ResultSinkType[ListType[StructType]]:
            return self._root._frpc_internal_send_user_defined_echo_list_struct(value)

        def set_map(self, value: MapType[BuiltinString, BuiltinI32]) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_map(value)

        def set_map_reply(self, value: MapType[BuiltinString, BuiltinI32]) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_map_reply(value)

        def get_map(self) -> ResultSinkType[MapType[BuiltinString, BuiltinI32]]:
            return self._root._frpc_internal_send_user_defined_get_map()

        def echo_map(self, value: MapType[BuiltinString, BuiltinI32]) -> ResultSinkType[MapType[BuiltinString, BuiltinI32]]:
            return self._root._frpc_internal_send_user_defined_echo_map(value)

        def set_map_list_enum(self, value: MapType[BuiltinString, ListType[EnumType]]) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_map_list_enum(value)

        def set_map_list_enum_reply(self, value: MapType[BuiltinString, ListType[EnumType]]) -> ResultSinkType[None]:
            return self._root._frpc_internal_send_user_defined_set_map_list_enum_reply(value)

        def get_map_list_enum(self) -> ResultSinkType[MapType[BuiltinString, ListType[EnumType]]]:
            return self._root._frpc_internal_send_user_defined_get_map_list_enum()

        def echo_map_list_enum(self, value: MapType[BuiltinString, ListType[EnumType]]) -> ResultSinkType[MapType[BuiltinString, ListType[EnumType]]]:
            return self._root._frpc_internal_send_user_defined_echo_map_list_enum(value)

    def __init__(self) -> None:
        self._connector: Connector | None = None
        self._builtins = OutboundApi.Builtins(self)
        self._user_defined = OutboundApi.UserDefined(self)

    @property
    def builtins(self) -> Builtins:
        return self._builtins

    @property
    def user_defined(self) -> UserDefined:
        return self._user_defined

    def _frpc_internal_send_builtins_empty(self) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x334e)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x334e)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_empty(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_bool(self, value: BuiltinBool) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x80ec)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_bool(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x80ec)
        Codec.encode_frpc_bool(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_bool_reply(self, value: BuiltinBool) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb803)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_bool(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xb803)
        Codec.encode_frpc_bool(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_bool_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_bool(self) -> ResultSinkType[BuiltinBool]:
        parts: ResultParts[BuiltinBool] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x7bc8)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x7bc8)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_bool(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_bool(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_bool(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_bool(self, value: BuiltinBool) -> ResultSinkType[BuiltinBool]:
        parts: ResultParts[BuiltinBool] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x64e1)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_bool(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x64e1)
        Codec.encode_frpc_bool(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_bool(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_bool(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_bool(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_bytes(self, value: BuiltinBytes) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x2777)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_bytes(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x2777)
        Codec.encode_frpc_bytes(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_bytes_reply(self, value: BuiltinBytes) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x18cc)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_bytes(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x18cc)
        Codec.encode_frpc_bytes(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_bytes_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_bytes(self) -> ResultSinkType[BuiltinBytes]:
        parts: ResultParts[BuiltinBytes] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xede3)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xede3)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_bytes(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_bytes(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_bytes(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_bytes(self, value: BuiltinBytes) -> ResultSinkType[BuiltinBytes]:
        parts: ResultParts[BuiltinBytes] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x8598)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_bytes(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x8598)
        Codec.encode_frpc_bytes(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_bytes(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_bytes(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_bytes(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_f32(self, value: BuiltinF32) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x5857)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_f32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x5857)
        Codec.encode_frpc_f32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_f32_reply(self, value: BuiltinF32) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x16ec)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_f32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x16ec)
        Codec.encode_frpc_f32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_f32_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_f32(self) -> ResultSinkType[BuiltinF32]:
        parts: ResultParts[BuiltinF32] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x8dbb)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x8dbb)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_f32(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_f32(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_f32(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_f32(self, value: BuiltinF32) -> ResultSinkType[BuiltinF32]:
        parts: ResultParts[BuiltinF32] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x2c70)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_f32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x2c70)
        Codec.encode_frpc_f32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_f32(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_f32(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_f32(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_f64(self, value: BuiltinF64) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x95dc)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_f64(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x95dc)
        Codec.encode_frpc_f64(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_f64_reply(self, value: BuiltinF64) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xf0b3)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_f64(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xf0b3)
        Codec.encode_frpc_f64(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_f64_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_f64(self) -> ResultSinkType[BuiltinF64]:
        parts: ResultParts[BuiltinF64] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xa090)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xa090)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_f64(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_f64(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_f64(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_f64(self, value: BuiltinF64) -> ResultSinkType[BuiltinF64]:
        parts: ResultParts[BuiltinF64] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xf9e7)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_f64(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xf9e7)
        Codec.encode_frpc_f64(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_f64(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_f64(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_f64(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_i16(self, value: BuiltinI16) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xebfc)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i16(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xebfc)
        Codec.encode_frpc_i16(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_i16_reply(self, value: BuiltinI16) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x1993)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i16(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x1993)
        Codec.encode_frpc_i16(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_i16_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_i16(self) -> ResultSinkType[BuiltinI16]:
        parts: ResultParts[BuiltinI16] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xc700)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xc700)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_i16(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i16(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_i16(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_i16(self, value: BuiltinI16) -> ResultSinkType[BuiltinI16]:
        parts: ResultParts[BuiltinI16] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x9707)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i16(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x9707)
        Codec.encode_frpc_i16(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_i16(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i16(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_i16(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_i32(self, value: BuiltinI32) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xef4a)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xef4a)
        Codec.encode_frpc_i32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_i32_reply(self, value: BuiltinI32) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x4b49)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x4b49)
        Codec.encode_frpc_i32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_i32_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_i32(self) -> ResultSinkType[BuiltinI32]:
        parts: ResultParts[BuiltinI32] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x7b06)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x7b06)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_i32(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i32(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_i32(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_i32(self, value: BuiltinI32) -> ResultSinkType[BuiltinI32]:
        parts: ResultParts[BuiltinI32] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x93b9)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x93b9)
        Codec.encode_frpc_i32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_i32(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i32(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_i32(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_i64(self, value: BuiltinI64) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x7f95)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i64(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x7f95)
        Codec.encode_frpc_i64(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_i64_reply(self, value: BuiltinI64) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xeb42)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i64(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xeb42)
        Codec.encode_frpc_i64(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_i64_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_i64(self) -> ResultSinkType[BuiltinI64]:
        parts: ResultParts[BuiltinI64] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x1701)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x1701)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_i64(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i64(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_i64(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_i64(self, value: BuiltinI64) -> ResultSinkType[BuiltinI64]:
        parts: ResultParts[BuiltinI64] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x0a3a)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i64(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x0a3a)
        Codec.encode_frpc_i64(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_i64(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i64(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_i64(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_i8(self, value: BuiltinI8) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x1d6d)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i8(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x1d6d)
        Codec.encode_frpc_i8(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_i8_reply(self, value: BuiltinI8) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x89aa)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i8(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x89aa)
        Codec.encode_frpc_i8(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_i8_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_i8(self) -> ResultSinkType[BuiltinI8]:
        parts: ResultParts[BuiltinI8] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xac81)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xac81)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_i8(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i8(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_i8(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_i8(self, value: BuiltinI8) -> ResultSinkType[BuiltinI8]:
        parts: ResultParts[BuiltinI8] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x9420)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_i8(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x9420)
        Codec.encode_frpc_i8(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_i8(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_i8(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_i8(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_string(self, value: BuiltinString) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xf875)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_string(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xf875)
        Codec.encode_frpc_string(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_string_reply(self, value: BuiltinString) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x04e2)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_string(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x04e2)
        Codec.encode_frpc_string(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_string_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_string(self) -> ResultSinkType[BuiltinString]:
        parts: ResultParts[BuiltinString] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xf5a1)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xf5a1)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_string(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_string(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_string(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_string(self, value: BuiltinString) -> ResultSinkType[BuiltinString]:
        parts: ResultParts[BuiltinString] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb55c)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_string(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xb55c)
        Codec.encode_frpc_string(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_string(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_string(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_string(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_u16(self, value: BuiltinU16) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xd590)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xd590)
        Codec.encode_frpc_u16(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_u16_reply(self, value: BuiltinU16) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x9b0f)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x9b0f)
        Codec.encode_frpc_u16(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_u16_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_u16(self) -> ResultSinkType[BuiltinU16]:
        parts: ResultParts[BuiltinU16] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xaa8c)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xaa8c)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_u16(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u16(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_u16(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_u16(self, value: BuiltinU16) -> ResultSinkType[BuiltinU16]:
        parts: ResultParts[BuiltinU16] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xe593)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xe593)
        Codec.encode_frpc_u16(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_u16(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u16(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_u16(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_u32(self, value: BuiltinU32) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb016)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xb016)
        Codec.encode_frpc_u32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_u32_reply(self, value: BuiltinU32) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xa23d)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xa23d)
        Codec.encode_frpc_u32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_u32_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_u32(self) -> ResultSinkType[BuiltinU32]:
        parts: ResultParts[BuiltinU32] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x875a)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x875a)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_u32(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u32(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_u32(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_u32(self, value: BuiltinU32) -> ResultSinkType[BuiltinU32]:
        parts: ResultParts[BuiltinU32] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x4cbd)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x4cbd)
        Codec.encode_frpc_u32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_u32(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u32(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_u32(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_u64(self, value: BuiltinU64) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x4c11)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u64(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x4c11)
        Codec.encode_frpc_u64(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_u64_reply(self, value: BuiltinU64) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xba96)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u64(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xba96)
        Codec.encode_frpc_u64(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_u64_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_u64(self) -> ResultSinkType[BuiltinU64]:
        parts: ResultParts[BuiltinU64] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x3e25)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x3e25)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_u64(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u64(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_u64(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_u64(self, value: BuiltinU64) -> ResultSinkType[BuiltinU64]:
        parts: ResultParts[BuiltinU64] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xd2be)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u64(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xd2be)
        Codec.encode_frpc_u64(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_u64(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u64(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_u64(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_set_u8(self, value: BuiltinU8) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x7b51)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u8(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x7b51)
        Codec.encode_frpc_u8(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_builtins_set_u8_reply(self, value: BuiltinU8) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xa9d6)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u8(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xa9d6)
        Codec.encode_frpc_u8(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_set_u8_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_get_u8(self) -> ResultSinkType[BuiltinU8]:
        parts: ResultParts[BuiltinU8] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x7cbd)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x7cbd)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_get_u8(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u8(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_u8(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_builtins_echo_u8(self, value: BuiltinU8) -> ResultSinkType[BuiltinU8]:
        parts: ResultParts[BuiltinU8] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xcd4c)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u8(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xcd4c)
        Codec.encode_frpc_u8(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_builtins_echo_u8(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_u8(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_u8(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_set_struct(self, value: StructType) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb62e)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_struct_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xb62e)
        Codec.encode_frpc_struct_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_user_defined_set_struct_reply(self, value: StructType) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb1c5)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_struct_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xb1c5)
        Codec.encode_frpc_struct_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_set_struct_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_get_struct(self) -> ResultSinkType[StructType]:
        parts: ResultParts[StructType] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x87c2)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x87c2)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_get_struct(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_struct_type(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_struct_type(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_echo_struct(self, value: StructType) -> ResultSinkType[StructType]:
        parts: ResultParts[StructType] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x3abd)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_struct_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x3abd)
        Codec.encode_frpc_struct_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_echo_struct(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_struct_type(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_struct_type(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_set_enum(self, value: EnumType) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x1d96)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_enum_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x1d96)
        Codec.encode_frpc_enum_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_user_defined_set_enum_reply(self, value: EnumType) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x03bd)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_enum_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x03bd)
        Codec.encode_frpc_enum_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_set_enum_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_get_enum(self) -> ResultSinkType[EnumType]:
        parts: ResultParts[EnumType] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x9cb2)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x9cb2)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_get_enum(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_enum_type(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_enum_type(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_echo_enum(self, value: EnumType) -> ResultSinkType[EnumType]:
        parts: ResultParts[EnumType] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x4c49)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_enum_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x4c49)
        Codec.encode_frpc_enum_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_echo_enum(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_enum_type(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_enum_type(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_set_alternative(self, value: Alternative) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xeb4a)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_alternative(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xeb4a)
        Codec.encode_frpc_alternative(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_user_defined_set_alternative_reply(self, value: Alternative) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x6749)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_alternative(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x6749)
        Codec.encode_frpc_alternative(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_set_alternative_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_get_alternative(self) -> ResultSinkType[Alternative]:
        parts: ResultParts[Alternative] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xcb46)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xcb46)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_get_alternative(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_alternative(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_alternative(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_echo_alternative(self, value: Alternative) -> ResultSinkType[Alternative]:
        parts: ResultParts[Alternative] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x8bff)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_alternative(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x8bff)
        Codec.encode_frpc_alternative(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_echo_alternative(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_alternative(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_alternative(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_set_list(self, value: ListType[BuiltinString]) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb7d7)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_list_frpc_string(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xb7d7)
        Codec.encode_frpc_list_frpc_string(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_user_defined_set_list_reply(self, value: ListType[BuiltinString]) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x5a6c)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_list_frpc_string(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x5a6c)
        Codec.encode_frpc_list_frpc_string(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_set_list_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_get_list(self) -> ResultSinkType[ListType[BuiltinString]]:
        parts: ResultParts[ListType[BuiltinString]] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x00c3)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x00c3)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_get_list(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_list_frpc_string(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_list_frpc_string(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_echo_list(self, value: ListType[BuiltinString]) -> ResultSinkType[ListType[BuiltinString]]:
        parts: ResultParts[ListType[BuiltinString]] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xab94)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_list_frpc_string(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xab94)
        Codec.encode_frpc_list_frpc_string(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_echo_list(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_list_frpc_string(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_list_frpc_string(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_set_list_struct(self, value: ListType[StructType]) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x7cb1)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_list_frpc_struct_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x7cb1)
        Codec.encode_frpc_list_frpc_struct_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_user_defined_set_list_struct_reply(self, value: ListType[StructType]) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xb5f6)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_list_frpc_struct_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xb5f6)
        Codec.encode_frpc_list_frpc_struct_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_set_list_struct_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_get_list_struct(self) -> ResultSinkType[ListType[StructType]]:
        parts: ResultParts[ListType[StructType]] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x1245)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x1245)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_get_list_struct(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_list_frpc_struct_type(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_list_frpc_struct_type(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_echo_list_struct(self, value: ListType[StructType]) -> ResultSinkType[ListType[StructType]]:
        parts: ResultParts[ListType[StructType]] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x96f4)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_list_frpc_struct_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x96f4)
        Codec.encode_frpc_list_frpc_struct_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_echo_list_struct(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_list_frpc_struct_type(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_list_frpc_struct_type(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_set_map(self, value: MapType[BuiltinString, BuiltinI32]) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xe6ef)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_map_frpc_string_frpc_i32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xe6ef)
        Codec.encode_frpc_map_frpc_string_frpc_i32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_user_defined_set_map_reply(self, value: MapType[BuiltinString, BuiltinI32]) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x6934)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_map_frpc_string_frpc_i32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x6934)
        Codec.encode_frpc_map_frpc_string_frpc_i32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_set_map_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_get_map(self) -> ResultSinkType[MapType[BuiltinString, BuiltinI32]]:
        parts: ResultParts[MapType[BuiltinString, BuiltinI32]] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0xbd0b)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0xbd0b)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_get_map(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_map_frpc_string_frpc_i32(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_map_frpc_string_frpc_i32(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_echo_map(self, value: MapType[BuiltinString, BuiltinI32]) -> ResultSinkType[MapType[BuiltinString, BuiltinI32]]:
        parts: ResultParts[MapType[BuiltinString, BuiltinI32]] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x71b2)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_map_frpc_string_frpc_i32(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x71b2)
        Codec.encode_frpc_map_frpc_string_frpc_i32(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_echo_map(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_map_frpc_string_frpc_i32(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_map_frpc_string_frpc_i32(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_set_map_list_enum(self, value: MapType[BuiltinString, ListType[EnumType]]) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = 0

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x4f60)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x4f60)
        Codec.encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 0)
        return parts.sink

    def _frpc_internal_send_user_defined_set_map_list_enum_reply(self, value: MapType[BuiltinString, ListType[EnumType]]) -> ResultSinkType[None]:
        parts: ResultParts[None] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x321f)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x321f)
        Codec.encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_set_map_list_enum_reply(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        del buffer
        slot.source.set_value()
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_get_map_list_enum(self) -> ResultSinkType[MapType[BuiltinString, ListType[EnumType]]]:
        parts: ResultParts[MapType[BuiltinString, ListType[EnumType]]] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x094c)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x094c)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_get_map_list_enum(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
        return make_error_ok()

    def _frpc_internal_send_user_defined_echo_map_list_enum(self, value: MapType[BuiltinString, ListType[EnumType]]) -> ResultSinkType[MapType[BuiltinString, ListType[EnumType]]]:
        parts: ResultParts[MapType[BuiltinString, ListType[EnumType]]] = make_result()
        connector = self._connector
        if connector is None:
            parts.source.set_error(make_error_api_not_bound())
            return parts.sink
        message_buffer = connector.prepare_message_buffer()
        if message_buffer is None:
            parts.source.set_error(make_error_buffer_busy())
            return parts.sink

        correlation = connector.create_correlation()

        body_probe = message_buffer.view(len(message_buffer), 0)
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, correlation)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_u16(message_buffer, body_probe, 0x3ddd)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink
        err, body_probe = Codec.check_encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(message_buffer, body_probe, value)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        body_len = len(message_buffer)
        size_probe = message_buffer.view(len(message_buffer), 0)
        err, size_probe = Codec.check_encode_frpc_size(message_buffer, size_probe, body_len)
        if err != make_error_ok():
            parts.source.set_error(err)
            return parts.sink

        buffer = message_buffer.view(0, len(message_buffer))
        Codec.encode_frpc_size(buffer, body_len)
        Codec.encode_frpc_u16(buffer, correlation)
        Codec.encode_frpc_u16(buffer, 0x3ddd)
        Codec.encode_frpc_map_frpc_string_frpc_list_frpc_enum_type(buffer, value)

        connector.flush_message_buffer(buffer, parts.source, correlation, 1000)
        return parts.sink

    def _frpc_internal_receive_user_defined_echo_map_list_enum(self, slot: ActiveCallBufferType.ElementType, buffer: MessageBufferType.ConstViewType) -> ErrorType:
        check_buffer = buffer.subview(0)
        err = Codec.check_decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(check_buffer)
        if err != make_error_ok():
            slot.source.set_error(err)
            connector = self._connector
            assert connector is not None
            connector.finalize_pending_message(slot)
            connector.release_message_buffer()
            return err
        value = Codec.decode_frpc_map_frpc_string_frpc_list_frpc_enum_type(buffer)
        slot.source.set_value(value)
        connector = self._connector
        assert connector is not None
        connector.finalize_pending_message(slot)
        connector.release_message_buffer()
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
        slot = connector.get_pending_message(correlation)
        if slot is None:
            return make_error_no_pending_message_slot()

        match call_id:
            case 0x334e:
                return self._frpc_internal_receive_builtins_empty(slot, buffer)
            case 0xb803:
                return self._frpc_internal_receive_builtins_set_bool_reply(slot, buffer)
            case 0x7bc8:
                return self._frpc_internal_receive_builtins_get_bool(slot, buffer)
            case 0x64e1:
                return self._frpc_internal_receive_builtins_echo_bool(slot, buffer)
            case 0x18cc:
                return self._frpc_internal_receive_builtins_set_bytes_reply(slot, buffer)
            case 0xede3:
                return self._frpc_internal_receive_builtins_get_bytes(slot, buffer)
            case 0x8598:
                return self._frpc_internal_receive_builtins_echo_bytes(slot, buffer)
            case 0x16ec:
                return self._frpc_internal_receive_builtins_set_f32_reply(slot, buffer)
            case 0x8dbb:
                return self._frpc_internal_receive_builtins_get_f32(slot, buffer)
            case 0x2c70:
                return self._frpc_internal_receive_builtins_echo_f32(slot, buffer)
            case 0xf0b3:
                return self._frpc_internal_receive_builtins_set_f64_reply(slot, buffer)
            case 0xa090:
                return self._frpc_internal_receive_builtins_get_f64(slot, buffer)
            case 0xf9e7:
                return self._frpc_internal_receive_builtins_echo_f64(slot, buffer)
            case 0x1993:
                return self._frpc_internal_receive_builtins_set_i16_reply(slot, buffer)
            case 0xc700:
                return self._frpc_internal_receive_builtins_get_i16(slot, buffer)
            case 0x9707:
                return self._frpc_internal_receive_builtins_echo_i16(slot, buffer)
            case 0x4b49:
                return self._frpc_internal_receive_builtins_set_i32_reply(slot, buffer)
            case 0x7b06:
                return self._frpc_internal_receive_builtins_get_i32(slot, buffer)
            case 0x93b9:
                return self._frpc_internal_receive_builtins_echo_i32(slot, buffer)
            case 0xeb42:
                return self._frpc_internal_receive_builtins_set_i64_reply(slot, buffer)
            case 0x1701:
                return self._frpc_internal_receive_builtins_get_i64(slot, buffer)
            case 0x0a3a:
                return self._frpc_internal_receive_builtins_echo_i64(slot, buffer)
            case 0x89aa:
                return self._frpc_internal_receive_builtins_set_i8_reply(slot, buffer)
            case 0xac81:
                return self._frpc_internal_receive_builtins_get_i8(slot, buffer)
            case 0x9420:
                return self._frpc_internal_receive_builtins_echo_i8(slot, buffer)
            case 0x04e2:
                return self._frpc_internal_receive_builtins_set_string_reply(slot, buffer)
            case 0xf5a1:
                return self._frpc_internal_receive_builtins_get_string(slot, buffer)
            case 0xb55c:
                return self._frpc_internal_receive_builtins_echo_string(slot, buffer)
            case 0x9b0f:
                return self._frpc_internal_receive_builtins_set_u16_reply(slot, buffer)
            case 0xaa8c:
                return self._frpc_internal_receive_builtins_get_u16(slot, buffer)
            case 0xe593:
                return self._frpc_internal_receive_builtins_echo_u16(slot, buffer)
            case 0xa23d:
                return self._frpc_internal_receive_builtins_set_u32_reply(slot, buffer)
            case 0x875a:
                return self._frpc_internal_receive_builtins_get_u32(slot, buffer)
            case 0x4cbd:
                return self._frpc_internal_receive_builtins_echo_u32(slot, buffer)
            case 0xba96:
                return self._frpc_internal_receive_builtins_set_u64_reply(slot, buffer)
            case 0x3e25:
                return self._frpc_internal_receive_builtins_get_u64(slot, buffer)
            case 0xd2be:
                return self._frpc_internal_receive_builtins_echo_u64(slot, buffer)
            case 0xa9d6:
                return self._frpc_internal_receive_builtins_set_u8_reply(slot, buffer)
            case 0x7cbd:
                return self._frpc_internal_receive_builtins_get_u8(slot, buffer)
            case 0xcd4c:
                return self._frpc_internal_receive_builtins_echo_u8(slot, buffer)
            case 0xb1c5:
                return self._frpc_internal_receive_user_defined_set_struct_reply(slot, buffer)
            case 0x87c2:
                return self._frpc_internal_receive_user_defined_get_struct(slot, buffer)
            case 0x3abd:
                return self._frpc_internal_receive_user_defined_echo_struct(slot, buffer)
            case 0x03bd:
                return self._frpc_internal_receive_user_defined_set_enum_reply(slot, buffer)
            case 0x9cb2:
                return self._frpc_internal_receive_user_defined_get_enum(slot, buffer)
            case 0x4c49:
                return self._frpc_internal_receive_user_defined_echo_enum(slot, buffer)
            case 0x6749:
                return self._frpc_internal_receive_user_defined_set_alternative_reply(slot, buffer)
            case 0xcb46:
                return self._frpc_internal_receive_user_defined_get_alternative(slot, buffer)
            case 0x8bff:
                return self._frpc_internal_receive_user_defined_echo_alternative(slot, buffer)
            case 0x5a6c:
                return self._frpc_internal_receive_user_defined_set_list_reply(slot, buffer)
            case 0x00c3:
                return self._frpc_internal_receive_user_defined_get_list(slot, buffer)
            case 0xab94:
                return self._frpc_internal_receive_user_defined_echo_list(slot, buffer)
            case 0xb5f6:
                return self._frpc_internal_receive_user_defined_set_list_struct_reply(slot, buffer)
            case 0x1245:
                return self._frpc_internal_receive_user_defined_get_list_struct(slot, buffer)
            case 0x96f4:
                return self._frpc_internal_receive_user_defined_echo_list_struct(slot, buffer)
            case 0x6934:
                return self._frpc_internal_receive_user_defined_set_map_reply(slot, buffer)
            case 0xbd0b:
                return self._frpc_internal_receive_user_defined_get_map(slot, buffer)
            case 0x71b2:
                return self._frpc_internal_receive_user_defined_echo_map(slot, buffer)
            case 0x321f:
                return self._frpc_internal_receive_user_defined_set_map_list_enum_reply(slot, buffer)
            case 0x094c:
                return self._frpc_internal_receive_user_defined_get_map_list_enum(slot, buffer)
            case 0x3ddd:
                return self._frpc_internal_receive_user_defined_echo_map_list_enum(slot, buffer)
            case _:
                return make_error_invalid_call_id()

