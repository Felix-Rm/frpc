from collections.abc import Callable
from enum import IntEnum
from typing import Any, Protocol

from frpc_config import ${cls::active_call_buffer_type}, ${cls::error_type}, ${fn::make_error_buffer_busy}, ${fn::make_error_internal_error}, ${fn::make_error_invalid_call_id}, ${fn::make_error_no_pending_message_slot}, ${fn::make_error_ok}, ${fn::make_error_response_timeout}, ${cls::message_buffer_type}, ${cls::native_async_type}, ${fn::native_async_to_result}, ${fn::now_ms}, ${cls::result_sink_type}


class _FrpcPeer(Protocol):
    def ${pfx::fn::attach}(self, connector: ${classname}) -> None: ...
    def ${pfx::fn::on_package}(self, buffer: ${cls::message_buffer_type}.${cls::const_view_type}) -> ${cls::error_type}: ...


class _FrpcHandlers(_FrpcPeer, Protocol):
    def ${pfx::fn::flush_replies}(self) -> None: ...


class ${typ::state}(IntEnum):
    ${enm::idle} = 0
    ${enm::receiving} = 1
    ${enm::call} = 2
    ${enm::call_write} = 3
    ${enm::reply} = 4
    ${enm::reply_write} = 5
    ${enm::handling} = 6


class ${classname}:
    def __init__(self, write: Callable[[${cls::message_buffer_type}.${cls::const_view_type}], ${cls::native_async_type}[int]], calls: _FrpcPeer, handlers: _FrpcHandlers, codec: object) -> None:
        self._${mem::write} = write
        self._${mem::buffer} = ${cls::message_buffer_type}()
        self._${mem::frame} = self._${mem::buffer}.view(0, 0)
        self._${mem::active_calls} = ${cls::active_call_buffer_type}()
        self._${mem::send_slot} = ${cls::active_call_buffer_type}.${cls::element_type}(0, None, 0, 0)
        self._${mem::transmit_state} = ${typ::state}.${enm::idle}
        self._${mem::write_result}: ${cls::result_sink_type}[int] | None = None
        self._${mem::correlation_state} = 0x9E37
        self._${mem::on_outbound_package} = calls.${pfx::fn::on_package}
        self._${mem::on_inbound_package} = handlers.${pfx::fn::on_package}
        self._${mem::flush_replies} = handlers.${pfx::fn::flush_replies}
        del codec
        calls.${pfx::fn::attach}(self)
        handlers.${pfx::fn::attach}(self)

    def ${fn::prepare_message_buffer}(self) -> ${cls::message_buffer_type} | None:
        if self._${mem::transmit_state} != ${typ::state}.${enm::idle}:
            return None
        self._${fn::release_buffer}()
        return self._${mem::buffer}

    def ${fn::release_message_buffer}(self) -> None:
        if self._${mem::transmit_state} != ${typ::state}.${enm::receiving}:
            return
        self._${fn::release_buffer}()

    def ${fn::hold_inbound}(self) -> None:
        if self._${mem::transmit_state} != ${typ::state}.${enm::idle}:
            return
        self._${mem::transmit_state} = ${typ::state}.${enm::handling}

    def ${fn::release_inbound}(self) -> None:
        if self._${mem::transmit_state} != ${typ::state}.${enm::handling}:
            return
        self._${mem::transmit_state} = ${typ::state}.${enm::idle}
        self._${mem::flush_replies}()

    def ${fn::flush_message_buffer}(self, remaining: ${cls::message_buffer_type}.${cls::view_type}, source: Any = None, correlation: int = 0, timeout_ms: int = 0) -> ${cls::error_type} | None:
        if source is not None:
            if self._${mem::transmit_state} == ${typ::state}.${enm::call} or self._${mem::transmit_state} == ${typ::state}.${enm::call_write}:
                source.${fn::set_error}(${fn::make_error_buffer_busy}())
                return None
            started_ms = ${fn::now_ms}()
            if correlation != 0:
                element = ${cls::active_call_buffer_type}.${cls::element_type}(correlation, None, timeout_ms, started_ms)
                if not self._${mem::active_calls}.insert(element) or self.${fn::get_pending_message}(correlation) is None:
                    source.${fn::set_error}(${fn::make_error_no_pending_message_slot}())
                    self._${fn::release_buffer}()
                    return None
            self._${mem::send_slot} = ${cls::active_call_buffer_type}.${cls::element_type}(correlation, source, timeout_ms, started_ms)
            self._${mem::transmit_state} = ${typ::state}.${enm::call}
            self.${fn::flush_message_buffer}(remaining)
            return None
        view = remaining.data()
        storage = self._${mem::buffer}.data()
        if not isinstance(view, memoryview) or not isinstance(storage, memoryview) or view.obj is not storage.obj or len(remaining) > len(self._${mem::buffer}):
            if self._${mem::transmit_state} == ${typ::state}.${enm::call}:
                self._${fn::complete_send_call}(${fn::make_error_internal_error}())
            self._${fn::release_buffer}()
            return ${fn::make_error_internal_error}()
        size = len(self._${mem::buffer}) - len(remaining)
        if not self._${mem::buffer}.resize(size):
            if self._${mem::transmit_state} == ${typ::state}.${enm::call}:
                self._${fn::complete_send_call}(${fn::make_error_internal_error}())
            self._${fn::release_buffer}()
            return ${fn::make_error_internal_error}()
        self._${mem::frame} = self._${mem::buffer}.view(0, size)
        if self._${mem::transmit_state} != ${typ::state}.${enm::call}:
            self._${mem::transmit_state} = ${typ::state}.${enm::reply}
        self._${fn::start_write}()
        return ${fn::make_error_ok}()

    def ${fn::receive_data}(self, data: ${cls::message_buffer_type}.${cls::const_view_type}) -> int:
        self._${fn::expire_pending}()
        if self._${mem::transmit_state} != ${typ::state}.${enm::idle} and self._${mem::transmit_state} != ${typ::state}.${enm::receiving}:
            return 0
        consumed = 0
        while consumed < len(data) and (self._${mem::transmit_state} == ${typ::state}.${enm::idle} or self._${mem::transmit_state} == ${typ::state}.${enm::receiving}):
            target = self._${fn::receive_target}()
            if target == 0:
                self._${fn::release_buffer}()
                break
            if len(self._${mem::frame}) >= target:
                self._${fn::decode_incoming}()
                continue
            filled = len(self._${mem::frame})
            take = target - filled
            if take > len(data) - consumed:
                take = len(data) - consumed
            if not self._${mem::buffer}.resize(filled + take):
                self._${fn::release_buffer}()
                break
            dest = self._${mem::buffer}.view(filled, take)
            for i in range(take):
                dest[i] = data[consumed + i]
            self._${mem::frame} = self._${mem::buffer}.view(0, filled + take)
            self._${mem::transmit_state} = ${typ::state}.${enm::receiving}
            consumed += take
            if len(self._${mem::frame}) >= target:
                self._${fn::decode_incoming}()
        return consumed

    def _${fn::release_buffer}(self) -> None:
        self._${mem::buffer}.clear()
        self._${mem::frame} = self._${mem::buffer}.view(0, 0)
        self._${mem::transmit_state} = ${typ::state}.${enm::idle}

    def _${fn::decode_frame_size}(self, view: ${cls::message_buffer_type}.${cls::const_view_type}) -> tuple[bool, int, int]:
        value = 0
        width = 0
        shift = 0
        while shift < 64:
            if len(view) < 1:
                return False, 0, 0
            byte = view[0]
            view.advance(1)
            value |= (byte & 0x7F) << shift
            width += 1
            if (byte & 0x80) == 0:
                return True, value, width
            shift += 7
        return False, 0, 0

    def _${fn::receive_target}(self) -> int:
        if len(self._${mem::frame}) == 0:
            return 1
        probe = self._${mem::buffer}.const_view(0, len(self._${mem::frame}))
        ok, body_len, size_width = self._${fn::decode_frame_size}(probe)
        if not ok:
            if len(self._${mem::frame}) >= 10:
                return 0
            return len(self._${mem::frame}) + 1
        total = size_width + body_len
        if total < len(self._${mem::frame}):
            return 0
        if not self._${mem::buffer}.resize(total):
            return 0
        self._${mem::frame} = self._${mem::buffer}.view(0, len(self._${mem::frame}))
        return total

    def _${fn::start_write}(self) -> None:
        if self._${mem::write} is None or (self._${mem::transmit_state} != ${typ::state}.${enm::call} and self._${mem::transmit_state} != ${typ::state}.${enm::reply}):
            return
        if len(self._${mem::frame}) == 0:
            self._${fn::complete_send_call}(${fn::make_error_ok}())
            self._${fn::release_buffer}()
            self._${mem::flush_replies}()
            return
        self._${mem::transmit_state} = ${typ::state}.${enm::call_write} if self._${mem::transmit_state} == ${typ::state}.${enm::call} else ${typ::state}.${enm::reply_write}
        self._${mem::write_result} = ${fn::native_async_to_result}(self._${mem::write}(${cls::message_buffer_type}.${cls::const_view_type}(self._${mem::frame})))

        def handle_error(err: ${cls::error_type}) -> None:
            self._${fn::finish_write}(err, 0)

        def handle_result(n: int) -> None:
            if n == 0:
                self._${mem::transmit_state} = ${typ::state}.${enm::call} if self._${mem::transmit_state} == ${typ::state}.${enm::call_write} else ${typ::state}.${enm::reply}
                self._${fn::start_write}()
                return
            self._${fn::finish_write}(${fn::make_error_ok}(), n)

        self._${mem::write_result}.${fn::on_error}(handle_error)
        self._${mem::write_result}.${fn::on_result}(handle_result)

    def _${fn::complete_send_call}(self, err: ${cls::error_type}) -> None:
        if self._${mem::transmit_state} != ${typ::state}.${enm::call}:
            return
        self._${mem::transmit_state} = ${typ::state}.${enm::reply}
        correlation = self._${mem::send_slot}.${mem::correlation}
        self._${mem::send_slot}.${mem::correlation} = 0
        element = None if correlation == 0 else self.${fn::get_pending_message}(correlation)
        if correlation == 0 or element is not None:
            if err != ${fn::make_error_ok}():
                self._${mem::send_slot}.${mem::source}.${fn::set_error}(err)
            elif correlation == 0:
                self._${mem::send_slot}.${mem::source}.${fn::set_value}()
        if correlation != 0 and err == ${fn::make_error_ok}() and element is not None:
            element.${mem::source} = self._${mem::send_slot}.${mem::source}
            self._${mem::send_slot}.${mem::source} = None
            return
        if element is not None:
            self.${fn::finalize_pending_message}(element)
        self._${mem::send_slot}.${mem::source} = None

    def _${fn::finish_write}(self, err: ${cls::error_type}, n: int) -> None:
        if self._${mem::transmit_state} != ${typ::state}.${enm::call_write} and self._${mem::transmit_state} != ${typ::state}.${enm::reply_write}:
            return
        self._${mem::transmit_state} = ${typ::state}.${enm::call} if self._${mem::transmit_state} == ${typ::state}.${enm::call_write} else ${typ::state}.${enm::reply}
        if err != ${fn::make_error_ok}():
            self._${fn::complete_send_call}(err)
            self._${fn::release_buffer}()
            self._${mem::flush_replies}()
            return
        if n > len(self._${mem::frame}):
            n = len(self._${mem::frame})
        self._${mem::frame} = self._${mem::frame}.subview(n)
        if len(self._${mem::frame}) != 0:
            self._${fn::start_write}()
            return
        self._${fn::complete_send_call}(${fn::make_error_ok}())
        self._${fn::release_buffer}()
        self._${mem::flush_replies}()

    def _${fn::decode_incoming}(self) -> None:
        if (self._${mem::transmit_state} != ${typ::state}.${enm::idle} and self._${mem::transmit_state} != ${typ::state}.${enm::receiving}) or len(self._${mem::frame}) == 0:
            return
        target = self._${fn::receive_target}()
        if target == 0:
            self._${fn::release_buffer}()
            return
        if len(self._${mem::frame}) < target:
            return
        view = self._${mem::buffer}.const_view(0, len(self._${mem::frame}))
        probe = view.subview(0)
        ok, body_len, size_width = self._${fn::decode_frame_size}(probe)
        if not ok:
            self._${fn::release_buffer}()
            return
        remaining = view.subview(size_width, body_len)
        err = ${fn::make_error_invalid_call_id}()
        if self._${mem::on_outbound_package} is not None:
            remaining = view.subview(size_width, body_len)
            err = self._${mem::on_outbound_package}(remaining)
        if err != ${fn::make_error_ok}() and self._${mem::on_inbound_package} is not None:
            remaining = view.subview(size_width, body_len)
            err = self._${mem::on_inbound_package}(remaining)
        del err
        if self._${mem::transmit_state} == ${typ::state}.${enm::receiving}:
            self._${fn::release_buffer}()
        if self._${mem::transmit_state} == ${typ::state}.${enm::idle}:
            self._${mem::flush_replies}()

    def _${fn::expire_pending}(self) -> None:
        now = ${fn::now_ms}()
        for slot in self._${mem::active_calls}:
            if slot.${mem::correlation} == 0:
                continue
            if (self._${mem::transmit_state} == ${typ::state}.${enm::call} or self._${mem::transmit_state} == ${typ::state}.${enm::call_write}) and slot.${mem::correlation} == self._${mem::send_slot}.${mem::correlation}:
                continue
            if slot.${mem::timeout_ms} != 0 and ((now - slot.${mem::started_ms}) & 0xFFFFFFFF) >= slot.${mem::timeout_ms}:
                slot.${mem::source}.${fn::set_error}(${fn::make_error_response_timeout}())
                slot.${mem::correlation} = 0

    def ${fn::create_correlation}(self) -> int:
        while True:
            self._${mem::correlation_state} = (self._${mem::correlation_state} + 0x9E37) & 0xFFFF
            candidate = self._${mem::correlation_state}
            candidate ^= candidate >> 7
            candidate = (candidate * 0x9E37) & 0xFFFF
            candidate ^= candidate >> 9
            candidate = (candidate * 0x85EB) & 0xFFFF
            candidate ^= candidate >> 8
            candidate = (candidate & 0xFFFE) | ${correlation_parity}
            if candidate == 0:
                continue
            if self.${fn::get_pending_message}(candidate) is None:
                return candidate

    def ${fn::get_pending_message}(self, correlation: int) -> ${cls::active_call_buffer_type}.${cls::element_type} | None:
        if correlation == 0 or (correlation & 1) != ${correlation_parity}:
            return None
        for element in self._${mem::active_calls}:
            if element.${mem::correlation} == correlation:
                return element
        return None

    def ${fn::finalize_pending_message}(self, element: ${cls::active_call_buffer_type}.${cls::element_type}) -> None:
        element.${mem::correlation} = 0
