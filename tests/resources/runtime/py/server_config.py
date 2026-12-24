# DO NOT EDIT - frpc generated file

from collections.abc import Callable
from enum import IntEnum
from typing import Any, Self
import time

# Codec types

type BoolType = bool
type CharType = str
type U8Type = int
type I8Type = int
type U16Type = int
type I16Type = int
type U32Type = int
type I32Type = int
type U64Type = int
type I64Type = int
type F32Type = float
type F64Type = float
type SizeType = int


class StringType:
    def __init__(self, text: str | StringType = "") -> None:
        if isinstance(text, StringType):
            self._data = bytearray(text._data)
        else:
            self._data = bytearray(text.encode("utf-8"))

    def size(self) -> int:
        return len(self._data)

    def __len__(self) -> int:
        return len(self._data)

    def data(self) -> memoryview:
        return memoryview(self._data)

    def reserve(self, n: int) -> bool:
        del n
        return True

    def resize(self, n: int) -> bool:
        if n > len(self._data):
            self._data.extend(b"\x00" * (n - len(self._data)))
        else:
            del self._data[n:]
        return True

    def __eq__(self, other: object) -> bool:
        if isinstance(other, StringType):
            return self._data == other._data
        return NotImplemented

    def __hash__(self) -> int:
        return hash(bytes(self._data))


class BytesType:
    def __init__(self, data: bytes | bytearray | BytesType = b"") -> None:
        if isinstance(data, BytesType):
            self._data = bytearray(data._data)
        else:
            self._data = bytearray(data)

    def size(self) -> int:
        return len(self._data)

    def __len__(self) -> int:
        return len(self._data)

    def data(self) -> memoryview:
        return memoryview(self._data)

    def reserve(self, n: int) -> bool:
        del n
        return True

    def resize(self, n: int) -> bool:
        if n > len(self._data):
            self._data.extend(b"\x00" * (n - len(self._data)))
        else:
            del self._data[n:]
        return True

    def __eq__(self, other: object) -> bool:
        if isinstance(other, BytesType):
            return self._data == other._data
        return NotImplemented

    def __hash__(self) -> int:
        return hash(bytes(self._data))


class _list_iterator_type[T]:
    def __init__(self, items: list[T], index: int) -> None:
        self._items = items
        self._index = index

    def value(self) -> T:
        return self._items[self._index]

    def __iter__(self) -> Self:
        return self

    def __next__(self) -> Self:
        self._index += 1
        if self._index >= len(self._items):
            raise StopIteration
        return self


class ListType[T]:
    IteratorType = _list_iterator_type

    def __init__(self, items: list[T] | None = None) -> None:
        self._items: list[T] = list(items) if items is not None else []

    def size(self) -> int:
        return len(self._items)

    def __len__(self) -> int:
        return len(self._items)

    def begin(self) -> _list_iterator_type[T]:
        return _list_iterator_type(self._items, 0)

    def end(self) -> _list_iterator_type[T]:
        return _list_iterator_type(self._items, len(self._items))

    def __iter__(self):
        return iter(self._items)

    def push_back(self, value: T) -> None:
        self._items.append(value)

    def reserve(self, n: int) -> bool:
        del n
        return True

    def clear(self) -> None:
        self._items.clear()


class _map_iterator_type[K, V]:
    def __init__(self, items: list[tuple[K, V]], index: int) -> None:
        self._items = items
        self._index = index

    def key(self) -> K:
        return self._items[self._index][0]

    def value(self) -> V:
        return self._items[self._index][1]

    def __iter__(self) -> Self:
        return self

    def __next__(self) -> Self:
        self._index += 1
        if self._index >= len(self._items):
            raise StopIteration
        return self


class MapType[K, V]:
    IteratorType = _map_iterator_type

    def __init__(self) -> None:
        self._items: dict[K, V] = {}

    def size(self) -> int:
        return len(self._items)

    def __len__(self) -> int:
        return len(self._items)

    def begin(self) -> _map_iterator_type[K, V]:
        return _map_iterator_type(list(self._items.items()), 0)

    def end(self) -> _map_iterator_type[K, V]:
        items = list(self._items.items())
        return _map_iterator_type(items, len(items))

    def __iter__(self) -> _map_iterator_type[K, V]:
        return _map_iterator_type(list(self._items.items()), -1)

    def insert(self, key: K, value: V) -> None:
        self._items[key] = value

    def clear(self) -> None:
        self._items.clear()


class AlternativeType:
    def __init__(self, index: int = 0, value: object | None = None) -> None:
        self._index = index
        self._value = value

    def index(self) -> int:
        return self._index

    def value(self, i: int) -> Any:
        del i
        return self._value


# Error

class ErrorType(IntEnum):
    Ok = 0
    NoPendingMessageSlot = 1
    ResponseTimeout = 2
    MsgTooLong = 3
    InvalidEnum = 4
    InvalidVariant = 5
    InvalidCallId = 6
    Incomplete = 7
    ApiNotBound = 8
    BufferBusy = 9
    TransportError = 10
    InternalError = 11


def make_error_ok() -> ErrorType:
    return ErrorType.Ok


def make_error_no_pending_message_slot() -> ErrorType:
    return ErrorType.NoPendingMessageSlot


def make_error_response_timeout() -> ErrorType:
    return ErrorType.ResponseTimeout


def make_error_msg_too_long() -> ErrorType:
    return ErrorType.MsgTooLong


def make_error_invalid_enum() -> ErrorType:
    return ErrorType.InvalidEnum


def make_error_invalid_variant() -> ErrorType:
    return ErrorType.InvalidVariant


def make_error_invalid_call_id() -> ErrorType:
    return ErrorType.InvalidCallId


def make_error_incomplete() -> ErrorType:
    return ErrorType.Incomplete


def make_error_api_not_bound() -> ErrorType:
    return ErrorType.ApiNotBound


def make_error_buffer_busy() -> ErrorType:
    return ErrorType.BufferBusy


def make_error_transport_error() -> ErrorType:
    return ErrorType.TransportError


def make_error_internal_error() -> ErrorType:
    return ErrorType.InternalError


# Timing

def now_ms() -> int:
    return int(time.monotonic() * 1000) & 0xFFFFFFFF


# Buffer types

class MessageBufferType:
    class ViewType:
        def __init__(self, owner: MessageBufferType, offset: int, length: int) -> None:
            self._owner = owner
            self._offset = offset
            self._length = length

        def size(self) -> int:
            return self._length

        def __len__(self) -> int:
            return self._length

        def empty(self) -> bool:
            return self._length == 0

        def data(self) -> memoryview:
            return memoryview(self._owner._storage)[self._offset : self._offset + self._length]

        def __getitem__(self, i: int) -> int:
            return self._owner._storage[self._offset + i]

        def __setitem__(self, i: int, value: int) -> None:
            self._owner._storage[self._offset + i] = value & 0xFF

        def subview(self, start: int, count: int | None = None) -> MessageBufferType.ViewType:
            off = self._length if start > self._length else start
            avail = self._length - off
            n = avail if count is None else (avail if count > avail else count)
            return MessageBufferType.ViewType(self._owner, self._offset + off, n)

        def advance(self, n: int) -> None:
            if n > self._length:
                n = self._length
            self._offset += n
            self._length -= n

    class ConstViewType(ViewType):
        def __init__(self, owner: MessageBufferType | MessageBufferType.ViewType, offset: int = 0, length: int = 0) -> None:
            if isinstance(owner, MessageBufferType.ViewType):
                super().__init__(owner._owner, owner._offset, owner._length)
            else:
                super().__init__(owner, offset, length)

        def __setitem__(self, i: int, value: int) -> None:
            raise TypeError("const view")

        def subview(self, start: int, count: int | None = None) -> MessageBufferType.ConstViewType:
            off = self._length if start > self._length else start
            avail = self._length - off
            n = avail if count is None else (avail if count > avail else count)
            return MessageBufferType.ConstViewType(self._owner, self._offset + off, n)

    def __init__(self, capacity: int = 0) -> None:
        self._storage = bytearray(capacity)
        if capacity:
            del self._storage[:]

    def size(self) -> int:
        return len(self._storage)

    def __len__(self) -> int:
        return len(self._storage)

    def data(self) -> memoryview:
        return memoryview(self._storage)

    def clear(self) -> None:
        self._storage.clear()

    def resize(self, n: int) -> bool:
        if n > len(self._storage):
            self._storage.extend(b"\x00" * (n - len(self._storage)))
        else:
            del self._storage[n:]
        return True

    def reserve(self, n: int) -> bool:
        del n
        return True

    def view(self, offset: int, count: int) -> ViewType:
        return MessageBufferType.ViewType(self, offset, count)

    def const_view(self, offset: int, count: int) -> ConstViewType:
        return MessageBufferType.ConstViewType(self, offset, count)


class _active_call_iterator_type:
    def __init__(self, slots: list[ActiveCallBufferType.ElementType], index: int) -> None:
        self._slots = slots
        self._index = index

    def value(self) -> ActiveCallBufferType.ElementType:
        return self._slots[self._index]

    def __iter__(self) -> Self:
        return self

    def __next__(self) -> Self:
        self._index += 1
        if self._index >= len(self._slots):
            raise StopIteration
        return self


class ActiveCallBufferType:
    class ElementType:
        def __init__(self, correlation: int, source: Any, timeout_ms: int, started_ms: int) -> None:
            self.correlation = correlation
            self.source = source
            self.timeout_ms = timeout_ms
            self.started_ms = started_ms

    def __init__(self) -> None:
        self._slots: list[ActiveCallBufferType.ElementType] = []

    def size(self) -> int:
        count = 0
        for element in self._slots:
            if element.correlation != 0:
                count += 1
        return count

    def __len__(self) -> int:
        return self.size()

    def insert(self, element: ElementType) -> bool:
        for index, slot in enumerate(self._slots):
            if slot.correlation == 0:
                self._slots[index] = element
                return True
        self._slots.append(element)
        return True

    IteratorType = _active_call_iterator_type

    def begin(self) -> _active_call_iterator_type:
        return _active_call_iterator_type(self._slots, 0)

    def end(self) -> _active_call_iterator_type:
        return _active_call_iterator_type(self._slots, len(self._slots))

    def __iter__(self):
        return iter(self._slots)

# Result types

class ResultSourceType[T]:
    def __init__(self) -> None:
        self._sink: ResultSinkType[T] | None = None

    def set_value(self, value: T | None = None) -> None:
        if self._sink is not None:
            self._sink._set_value(value)

    def set_error(self, err: ErrorType) -> None:
        if self._sink is not None:
            self._sink._set_error(err)


class ResultSinkType[T]:
    def __init__(self) -> None:
        self._source: ResultSourceType[T] | None = None
        self._on_result: Callable[..., None] | None = None
        self._on_error: Callable[[ErrorType], None] | None = None
        self._ready = False
        self._ok = False
        self._value: T | None = None
        self._err: ErrorType | None = None

    def on_result(self, fn: Callable[..., None]) -> None:
        self._on_result = fn
        if self._ok:
            if self._value is None:
                fn()
            else:
                fn(self._value)

    def on_error(self, fn: Callable[[ErrorType], None]) -> None:
        self._on_error = fn
        if self._err is not None:
            fn(self._err)

    def _set_value(self, value: T | None) -> None:
        if self._ready:
            return
        self._ready = True
        self._ok = True
        self._value = value
        if self._on_result is not None:
            if value is None:
                self._on_result()
            else:
                self._on_result(value)

    def _set_error(self, err: ErrorType) -> None:
        if self._ready:
            return
        self._ready = True
        self._err = err
        if self._on_error is not None:
            self._on_error(err)


class ResultParts[T]:
    def __init__(self, sink: ResultSinkType[T], source: ResultSourceType[T]) -> None:
        self.sink = sink
        self.source = source


def make_result() -> ResultParts[Any]:
    sink = ResultSinkType()
    source = ResultSourceType()
    parts = ResultParts(sink, source)
    parts.sink._source = parts.source
    parts.source._sink = parts.sink
    return parts
