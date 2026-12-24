# DO NOT EDIT - frpc generated file

from collections.abc import Callable
from enum import IntEnum
from typing import Any, Protocol

from .server_config import ActiveCallBufferType, ErrorType, make_error_buffer_busy, make_error_internal_error, make_error_invalid_call_id, make_error_no_pending_message_slot, make_error_ok, make_error_response_timeout, MessageBufferType, now_ms, ResultSinkType


class _FrpcPeer(Protocol):
    def frpc_attach(self, connector: Connector) -> None: ...
    def frpc_on_package(self, buffer: MessageBufferType.ConstViewType) -> ErrorType: ...


class State(IntEnum):
    Idle = 0
    Receiving = 1
    Call = 2
    CallWrite = 3
    Reply = 4
    ReplyWrite = 5


class Connector:
    def __init__(self, write: Callable[[MessageBufferType.ConstViewType], ResultSinkType[int]], calls: _FrpcPeer, handlers: _FrpcPeer, codec: object) -> None:
        self._write = write
        self._buffer = MessageBufferType()
        self._frame = self._buffer.view(0, 0)
        self._active_calls = ActiveCallBufferType()
        self._send_slot = ActiveCallBufferType.ElementType(0, None, 0, 0)
        self._transmit_state = State.Idle
        self._write_result: ResultSinkType[int] | None = None
        self._correlation_state = 0x9E37
        self._on_outbound_package = calls.frpc_on_package
        self._on_inbound_package = handlers.frpc_on_package
        del codec
        calls.frpc_attach(self)
        handlers.frpc_attach(self)

    def prepare_message_buffer(self) -> MessageBufferType | None:
        if self._transmit_state != State.Idle:
            return None
        self._release_buffer()
        return self._buffer

    def release_message_buffer(self) -> None:
        if self._transmit_state != State.Receiving:
            return
        self._release_buffer()

    def flush_message_buffer(self, remaining: MessageBufferType.ViewType, source: Any = None, correlation: int = 0, timeout_ms: int = 0) -> ErrorType | None:
        if source is not None:
            if self._transmit_state == State.Call or self._transmit_state == State.CallWrite:
                source.set_error(make_error_buffer_busy())
                return None
            started_ms = now_ms()
            if correlation != 0:
                element = ActiveCallBufferType.ElementType(correlation, None, timeout_ms, started_ms)
                if not self._active_calls.insert(element) or self.get_pending_message(correlation) is None:
                    source.set_error(make_error_no_pending_message_slot())
                    self._release_buffer()
                    return None
            self._send_slot = ActiveCallBufferType.ElementType(correlation, source, timeout_ms, started_ms)
            self._transmit_state = State.Call
            self.flush_message_buffer(remaining)
            return None
        view = remaining.data()
        storage = self._buffer.data()
        if not isinstance(view, memoryview) or not isinstance(storage, memoryview) or view.obj is not storage.obj or len(remaining) > len(self._buffer):
            if self._transmit_state == State.Call:
                self._complete_send_call(make_error_internal_error())
            self._release_buffer()
            return make_error_internal_error()
        size = len(self._buffer) - len(remaining)
        if not self._buffer.resize(size):
            if self._transmit_state == State.Call:
                self._complete_send_call(make_error_internal_error())
            self._release_buffer()
            return make_error_internal_error()
        self._frame = self._buffer.view(0, size)
        if self._transmit_state != State.Call:
            self._transmit_state = State.Reply
        self._start_write()
        return make_error_ok()

    def receive_data(self, data: MessageBufferType.ConstViewType) -> int:
        self._expire_pending()
        if self._transmit_state != State.Idle and self._transmit_state != State.Receiving:
            return 0
        consumed = 0
        while consumed < len(data) and (self._transmit_state == State.Idle or self._transmit_state == State.Receiving):
            target = self._receive_target()
            if target == 0:
                self._release_buffer()
                break
            if len(self._frame) >= target:
                self._decode_incoming()
                continue
            filled = len(self._frame)
            take = target - filled
            if take > len(data) - consumed:
                take = len(data) - consumed
            if not self._buffer.resize(filled + take):
                self._release_buffer()
                break
            dest = self._buffer.view(filled, take)
            for i in range(take):
                dest[i] = data[consumed + i]
            self._frame = self._buffer.view(0, filled + take)
            self._transmit_state = State.Receiving
            consumed += take
            if len(self._frame) >= target:
                self._decode_incoming()
        return consumed

    def _release_buffer(self) -> None:
        self._buffer.clear()
        self._frame = self._buffer.view(0, 0)
        self._transmit_state = State.Idle

    def _decode_frame_size(self, view: MessageBufferType.ConstViewType) -> tuple[bool, int, int]:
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

    def _receive_target(self) -> int:
        if len(self._frame) == 0:
            return 1
        probe = self._buffer.const_view(0, len(self._frame))
        ok, body_len, size_width = self._decode_frame_size(probe)
        if not ok:
            if len(self._frame) >= 10:
                return 0
            return len(self._frame) + 1
        total = size_width + body_len
        if total < len(self._frame):
            return 0
        if not self._buffer.resize(total):
            return 0
        self._frame = self._buffer.view(0, len(self._frame))
        return total

    def _start_write(self) -> None:
        if self._write is None or (self._transmit_state != State.Call and self._transmit_state != State.Reply):
            return
        if len(self._frame) == 0:
            self._complete_send_call(make_error_ok())
            self._release_buffer()
            return
        self._transmit_state = State.CallWrite if self._transmit_state == State.Call else State.ReplyWrite
        self._write_result = self._write(MessageBufferType.ConstViewType(self._frame))

        def handle_error(err: ErrorType) -> None:
            self._finish_write(err, 0)

        def handle_result(n: int) -> None:
            if n == 0:
                self._transmit_state = State.Call if self._transmit_state == State.CallWrite else State.Reply
                self._start_write()
                return
            self._finish_write(make_error_ok(), n)

        self._write_result.on_error(handle_error)
        self._write_result.on_result(handle_result)

    def _complete_send_call(self, err: ErrorType) -> None:
        if self._transmit_state != State.Call:
            return
        self._transmit_state = State.Reply
        correlation = self._send_slot.correlation
        self._send_slot.correlation = 0
        element = None if correlation == 0 else self.get_pending_message(correlation)
        if correlation == 0 or element is not None:
            if err != make_error_ok():
                self._send_slot.source.set_error(err)
            elif correlation == 0:
                self._send_slot.source.set_value()
        if correlation != 0 and err == make_error_ok() and element is not None:
            element.source = self._send_slot.source
            self._send_slot.source = None
            return
        if element is not None:
            self.finalize_pending_message(element)
        self._send_slot.source = None

    def _finish_write(self, err: ErrorType, n: int) -> None:
        if self._transmit_state != State.CallWrite and self._transmit_state != State.ReplyWrite:
            return
        self._transmit_state = State.Call if self._transmit_state == State.CallWrite else State.Reply
        if err != make_error_ok():
            self._complete_send_call(err)
            self._release_buffer()
            return
        if n > len(self._frame):
            n = len(self._frame)
        self._frame = self._frame.subview(n)
        if len(self._frame) != 0:
            self._start_write()
            return
        self._complete_send_call(make_error_ok())
        self._release_buffer()

    def _decode_incoming(self) -> None:
        if (self._transmit_state != State.Idle and self._transmit_state != State.Receiving) or len(self._frame) == 0:
            return
        target = self._receive_target()
        if target == 0:
            self._release_buffer()
            return
        if len(self._frame) < target:
            return
        view = self._buffer.const_view(0, len(self._frame))
        probe = view.subview(0)
        ok, body_len, size_width = self._decode_frame_size(probe)
        if not ok:
            self._release_buffer()
            return
        remaining = view.subview(size_width, body_len)
        err = make_error_invalid_call_id()
        if self._on_outbound_package is not None:
            remaining = view.subview(size_width, body_len)
            err = self._on_outbound_package(remaining)
        if err != make_error_ok() and self._on_inbound_package is not None:
            remaining = view.subview(size_width, body_len)
            err = self._on_inbound_package(remaining)
        del err
        if self._transmit_state != State.Receiving:
            return
        self._release_buffer()

    def _expire_pending(self) -> None:
        now = now_ms()
        for slot in self._active_calls:
            if slot.correlation == 0:
                continue
            if (self._transmit_state == State.Call or self._transmit_state == State.CallWrite) and slot.correlation == self._send_slot.correlation:
                continue
            if slot.timeout_ms != 0 and ((now - slot.started_ms) & 0xFFFFFFFF) >= slot.timeout_ms:
                slot.source.set_error(make_error_response_timeout())
                slot.correlation = 0

    def create_correlation(self) -> int:
        while True:
            self._correlation_state = (self._correlation_state + 0x9E37) & 0xFFFF
            candidate = self._correlation_state
            candidate ^= candidate >> 7
            candidate = (candidate * 0x9E37) & 0xFFFF
            candidate ^= candidate >> 9
            candidate = (candidate * 0x85EB) & 0xFFFF
            candidate ^= candidate >> 8
            if candidate == 0:
                continue
            if self.get_pending_message(candidate) is None:
                return candidate

    def get_pending_message(self, correlation: int) -> ActiveCallBufferType.ElementType | None:
        if correlation == 0:
            return None
        for element in self._active_calls:
            if element.correlation == correlation:
                return element
        return None

    def finalize_pending_message(self, element: ActiveCallBufferType.ElementType) -> None:
        element.correlation = 0
