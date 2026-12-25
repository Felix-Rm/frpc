from collections.abc import Callable, Generator
from enum import IntEnum
from typing import Any, Self
import asyncio
import inspect
import time

# Codec types

type ${typ::bool_type} = bool
type ${typ::char_type} = str
type ${typ::u8_type} = int
type ${typ::i8_type} = int
type ${typ::u16_type} = int
type ${typ::i16_type} = int
type ${typ::u32_type} = int
type ${typ::i32_type} = int
type ${typ::u64_type} = int
type ${typ::i64_type} = int
type ${typ::f32_type} = float
type ${typ::f64_type} = float
type ${typ::size_type} = int


type ${typ::string_type} = str
type ${typ::bytes_type} = bytes
${typ::list_type} = list
${typ::map_type} = dict
${typ::set_type} = set


def ${fn::string_size}(self: ${typ::string_type}) -> int:
    return len(self.encode("utf-8"))


def ${fn::string_data}(self: ${typ::string_type}) -> bytes:
    return self.encode("utf-8")


def ${fn::string_reserve}(self: ${typ::string_type}, n: int) -> bool:
    del self, n
    return True


def ${fn::string_resize}(self: ${typ::string_type}, n: int) -> bool:
    del self, n
    return False


def ${fn::bytes_size}(self: ${typ::bytes_type}) -> int:
    return len(self)


def ${fn::bytes_data}(self: ${typ::bytes_type}) -> bytes:
    return self


def ${fn::bytes_reserve}(self: ${typ::bytes_type}, n: int) -> bool:
    del self, n
    return True


def ${fn::bytes_resize}(self: ${typ::bytes_type}, n: int) -> bool:
    del self, n
    return False


def ${fn::list_size}(self: list) -> int:
    return len(self)


class _list_cursor:
    def __init__(self, items: list, index: int) -> None:
        self.items = items
        self.index = index


def ${fn::list_begin}(self: list) -> _list_cursor:
    return _list_cursor(self, 0)


def ${fn::list_end}(self: list) -> _list_cursor:
    return _list_cursor(self, len(self))


def ${fn::list_push_back}(self: list, value: object) -> None:
    self.append(value)


def ${fn::list_reserve}(self: list, n: int) -> bool:
    del self, n
    return True


def ${fn::list_clear}(self: list) -> None:
    self.clear()


def ${fn::list_iterator_value}(self: _list_cursor) -> object:
    return self.items[self.index]


def ${fn::list_iterator_next}(self: _list_cursor) -> _list_cursor:
    return _list_cursor(self.items, self.index + 1)


def ${fn::list_iterator_ne}(self: _list_cursor, other: _list_cursor) -> bool:
    return self.index != other.index


def ${fn::map_size}(self: dict) -> int:
    return len(self)


class _map_cursor:
    def __init__(self, items: list, index: int) -> None:
        self.items = items
        self.index = index


def ${fn::map_begin}(self: dict) -> _map_cursor:
    return _map_cursor(list(self.items()), 0)


def ${fn::map_end}(self: dict) -> _map_cursor:
    items = list(self.items())
    return _map_cursor(items, len(items))


def ${fn::map_insert}(self: dict, key: object, value: object) -> None:
    self[key] = value


def ${fn::map_clear}(self: dict) -> None:
    self.clear()


def ${fn::map_iterator_key}(self: _map_cursor) -> object:
    return self.items[self.index][0]


def ${fn::map_iterator_value}(self: _map_cursor) -> object:
    return self.items[self.index][1]


def ${fn::map_iterator_next}(self: _map_cursor) -> _map_cursor:
    return _map_cursor(self.items, self.index + 1)


def ${fn::map_iterator_ne}(self: _map_cursor, other: _map_cursor) -> bool:
    return self.index != other.index


def ${fn::set_size}(self: set) -> int:
    return len(self)


def ${fn::set_begin}(self: set) -> _list_cursor:
    return _list_cursor(list(self), 0)


def ${fn::set_end}(self: set) -> _list_cursor:
    items = list(self)
    return _list_cursor(items, len(items))


def ${fn::set_insert}(self: set, value: object) -> None:
    self.add(value)


def ${fn::set_reserve}(self: set, n: int) -> bool:
    del self, n
    return True


def ${fn::set_clear}(self: set) -> None:
    self.clear()


def ${fn::set_iterator_value}(self: _list_cursor) -> object:
    return self.items[self.index]


def ${fn::set_iterator_next}(self: _list_cursor) -> _list_cursor:
    return _list_cursor(self.items, self.index + 1)


def ${fn::set_iterator_ne}(self: _list_cursor, other: _list_cursor) -> bool:
    return self.index != other.index


${typ::alternative_type} = tuple


def ${fn::make_alternative}(index: int, value: object) -> ${typ::alternative_type}:
    return (index, value)


def ${fn::alternative_index}(self: ${typ::alternative_type}) -> int:
    return self[0]


def ${fn::alternative_value}(self: ${typ::alternative_type}, i: int) -> Any:
    del i
    return self[1]


# Error

class ${cls::error_type}(IntEnum):
    ${enm::ok} = 0
    ${enm::no_pending_message_slot} = 1
    ${enm::response_timeout} = 2
    ${enm::msg_too_long} = 3
    ${enm::invalid_enum} = 4
    ${enm::invalid_variant} = 5
    ${enm::invalid_call_id} = 6
    ${enm::incomplete} = 7
    ${enm::api_not_bound} = 8
    ${enm::buffer_busy} = 9
    ${enm::transport_error} = 10
    ${enm::internal_error} = 11


def ${fn::make_error_ok}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::ok}


def ${fn::make_error_no_pending_message_slot}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::no_pending_message_slot}


def ${fn::make_error_response_timeout}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::response_timeout}


def ${fn::make_error_msg_too_long}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::msg_too_long}


def ${fn::make_error_invalid_enum}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::invalid_enum}


def ${fn::make_error_invalid_variant}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::invalid_variant}


def ${fn::make_error_invalid_call_id}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::invalid_call_id}


def ${fn::make_error_incomplete}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::incomplete}


def ${fn::make_error_api_not_bound}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::api_not_bound}


def ${fn::make_error_buffer_busy}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::buffer_busy}


def ${fn::make_error_transport_error}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::transport_error}


def ${fn::make_error_internal_error}() -> ${cls::error_type}:
    return ${cls::error_type}.${enm::internal_error}


# Timing

def ${fn::now_ms}() -> int:
    return int(time.monotonic() * 1000) & 0xFFFFFFFF


# Buffer types

class ${cls::message_buffer_type}:
    class ${cls::view_type}:
        def __init__(self, owner: ${cls::message_buffer_type}, offset: int, length: int) -> None:
            self._${mem::owner} = owner
            self._${mem::offset} = offset
            self._${mem::length} = length

        def size(self) -> int:
            return self._${mem::length}

        def __len__(self) -> int:
            return self._${mem::length}

        def empty(self) -> bool:
            return self._${mem::length} == 0

        def data(self) -> memoryview:
            return memoryview(self._${mem::owner}._${mem::storage})[self._${mem::offset} : self._${mem::offset} + self._${mem::length}]

        def __getitem__(self, i: int) -> int:
            return self._${mem::owner}._${mem::storage}[self._${mem::offset} + i]

        def __setitem__(self, i: int, value: int) -> None:
            self._${mem::owner}._${mem::storage}[self._${mem::offset} + i] = value & 0xFF

        def subview(self, start: int, count: int | None = None) -> ${cls::message_buffer_type}.${cls::view_type}:
            off = self._${mem::length} if start > self._${mem::length} else start
            avail = self._${mem::length} - off
            n = avail if count is None else (avail if count > avail else count)
            return ${cls::message_buffer_type}.${cls::view_type}(self._${mem::owner}, self._${mem::offset} + off, n)

        def advance(self, n: int) -> None:
            if n > self._${mem::length}:
                n = self._${mem::length}
            self._${mem::offset} += n
            self._${mem::length} -= n

    class ${cls::const_view_type}(${cls::view_type}):
        def __init__(self, owner: ${cls::message_buffer_type} | ${cls::message_buffer_type}.${cls::view_type}, offset: int = 0, length: int = 0) -> None:
            if isinstance(owner, ${cls::message_buffer_type}.${cls::view_type}):
                super().__init__(owner._${mem::owner}, owner._${mem::offset}, owner._${mem::length})
            else:
                super().__init__(owner, offset, length)

        def __setitem__(self, i: int, value: int) -> None:
            raise TypeError("const view")

        def subview(self, start: int, count: int | None = None) -> ${cls::message_buffer_type}.${cls::const_view_type}:
            off = self._${mem::length} if start > self._${mem::length} else start
            avail = self._${mem::length} - off
            n = avail if count is None else (avail if count > avail else count)
            return ${cls::message_buffer_type}.${cls::const_view_type}(self._${mem::owner}, self._${mem::offset} + off, n)

    def __init__(self, capacity: int = 0) -> None:
        del capacity
        self._${mem::storage} = bytearray()

    def size(self) -> int:
        return len(self._${mem::storage})

    def __len__(self) -> int:
        return len(self._${mem::storage})

    def data(self) -> memoryview:
        return memoryview(self._${mem::storage})

    def clear(self) -> None:
        self._${mem::storage} = bytearray()

    def resize(self, n: int) -> bool:
        if n == len(self._${mem::storage}):
            return True
        next_storage = bytearray(n)
        keep = n if n < len(self._${mem::storage}) else len(self._${mem::storage})
        next_storage[:keep] = self._${mem::storage}[:keep]
        self._${mem::storage} = next_storage
        return True

    def reserve(self, n: int) -> bool:
        del n
        return True

    def view(self, offset: int, count: int) -> ${cls::view_type}:
        return ${cls::message_buffer_type}.${cls::view_type}(self, offset, count)

    def const_view(self, offset: int, count: int) -> ${cls::const_view_type}:
        return ${cls::message_buffer_type}.${cls::const_view_type}(self, offset, count)


class _active_call_iterator_type:
    def __init__(self, slots: list[${cls::active_call_buffer_type}.${cls::element_type}], index: int) -> None:
        self._${mem::slots} = slots
        self._${mem::index} = index

    def value(self) -> ${cls::active_call_buffer_type}.${cls::element_type}:
        return self._${mem::slots}[self._${mem::index}]

    def __iter__(self) -> Self:
        return self

    def __next__(self) -> Self:
        self._${mem::index} += 1
        if self._${mem::index} >= len(self._${mem::slots}):
            raise StopIteration
        return self


class ${cls::active_call_buffer_type}:
    class ${cls::element_type}:
        def __init__(self, correlation: int, source: Any, timeout_ms: int, started_ms: int) -> None:
            self.${mem::correlation} = correlation
            self.${mem::source} = source
            self.${mem::timeout_ms} = timeout_ms
            self.${mem::started_ms} = started_ms

    def __init__(self) -> None:
        self._${mem::slots}: list[${cls::active_call_buffer_type}.${cls::element_type}] = []

    def size(self) -> int:
        count = 0
        for element in self._${mem::slots}:
            if element.${mem::correlation} != 0:
                count += 1
        return count

    def __len__(self) -> int:
        return self.size()

    def insert(self, element: ${cls::element_type}) -> bool:
        for index, slot in enumerate(self._${mem::slots}):
            if slot.${mem::correlation} == 0:
                self._${mem::slots}[index] = element
                return True
        self._${mem::slots}.append(element)
        return True

    ${typ::iterator_type} = _active_call_iterator_type

    def begin(self) -> _active_call_iterator_type:
        return _active_call_iterator_type(self._${mem::slots}, 0)

    def end(self) -> _active_call_iterator_type:
        return _active_call_iterator_type(self._${mem::slots}, len(self._${mem::slots}))

    def __iter__(self):
        return iter(self._${mem::slots})

# Result types

class ${cls::result_error}(Exception):
    def __init__(self, error: ${cls::error_type}) -> None:
        super().__init__(error)
        self.${mem::error} = error


class ${cls::result_source_type}[T]:
    def __init__(self) -> None:
        self._${mem::sink}: ${cls::result_sink_type}[T] | None = None

    def ${fn::set_value}(self, value: T | None = None) -> None:
        if self._${mem::sink} is not None:
            self._${mem::sink}._${fn::set_value}(value)

    def ${fn::set_error}(self, err: ${cls::error_type}) -> None:
        if self._${mem::sink} is not None:
            self._${mem::sink}._${fn::set_error}(err)


class ${cls::result_sink_type}[T]:
    def __init__(self) -> None:
        self._${mem::source}: ${cls::result_source_type}[T] | None = None
        self._${mem::on_result}: Callable[..., None] | None = None
        self._${mem::on_error}: Callable[[${cls::error_type}], None] | None = None
        self._${mem::ready} = False
        self._${mem::ok} = False
        self._${mem::value}: T | None = None
        self._${mem::err}: ${cls::error_type} | None = None

    def ${fn::on_result}(self, fn: Callable[..., None]) -> None:
        self._${mem::on_result} = fn
        if self._${mem::ok}:
            if self._${mem::value} is None:
                fn()
            else:
                fn(self._${mem::value})

    def ${fn::on_error}(self, fn: Callable[[${cls::error_type}], None]) -> None:
        self._${mem::on_error} = fn
        if self._${mem::err} is not None:
            fn(self._${mem::err})

    def _${fn::set_value}(self, value: T | None) -> None:
        if self._${mem::ready}:
            return
        self._${mem::ready} = True
        self._${mem::ok} = True
        self._${mem::value} = value
        if self._${mem::on_result} is not None:
            if value is None:
                self._${mem::on_result}()
            else:
                self._${mem::on_result}(value)

    def _${fn::set_error}(self, err: ${cls::error_type}) -> None:
        if self._${mem::ready}:
            return
        self._${mem::ready} = True
        self._${mem::err} = err
        if self._${mem::on_error} is not None:
            self._${mem::on_error}(err)


class ${cls::result_parts}[T]:
    def __init__(self, sink: ${cls::result_sink_type}[T], source: ${cls::result_source_type}[T]) -> None:
        self.${mem::sink} = sink
        self.${mem::source} = source


def ${fn::make_result}() -> ${cls::result_parts}[Any]:
    sink = ${cls::result_sink_type}()
    source = ${cls::result_source_type}()
    parts = ${cls::result_parts}(sink, source)
    parts.${mem::sink}._${mem::source} = parts.${mem::source}
    parts.${mem::source}._${mem::sink} = parts.${mem::sink}
    return parts


class ${cls::native_async_type}[T]:
    def __init__(self, sink: ${cls::result_sink_type}[T]) -> None:
        self._${mem::sink} = sink

    def ${fn::release}(self) -> ${cls::result_sink_type}[T]:
        return self._${mem::sink}

    def ${fn::on_result}(self, fn: Callable[..., None]) -> None:
        self._${mem::sink}.${fn::on_result}(fn)

    def ${fn::on_error}(self, fn: Callable[[${cls::error_type}], None]) -> None:
        self._${mem::sink}.${fn::on_error}(fn)

    def __await__(self) -> Generator[Any, None, T | None]:
        if not self._${mem::sink}._${mem::ready}:
            waiter = asyncio.get_running_loop().create_future()

            def on_value(value: T | None = None) -> None:
                if not waiter.done():
                    waiter.set_result(value)

            def on_error(err: ${cls::error_type}) -> None:
                if not waiter.done():
                    waiter.set_exception(${cls::result_error}(err))

            self._${mem::sink}.${fn::on_result}(on_value)
            self._${mem::sink}.${fn::on_error}(on_error)
            yield from waiter.__await__()
        if self._${mem::sink}._${mem::err} is not None:
            raise ${cls::result_error}(self._${mem::sink}._${mem::err})
        return self._${mem::sink}._${mem::value}


def ${fn::result_to_native_async}[T](sink: ${cls::result_sink_type}[T]) -> ${cls::native_async_type}[T]:
    return ${cls::native_async_type}(sink)


def ${fn::native_async_to_result}(value: object) -> ${cls::result_sink_type}[Any]:
    if isinstance(value, ${cls::result_sink_type}):
        return value
    if isinstance(value, ${cls::native_async_type}):
        return value.${fn::release}()
    parts = ${fn::make_result}()
    if inspect.isawaitable(value):
        async def complete() -> None:
            try:
                result = await value
            except ${cls::result_error} as exc:
                parts.${mem::source}.${fn::set_error}(exc.${mem::error})
                return
            except Exception:
                parts.${mem::source}.${fn::set_error}(${fn::make_error_internal_error}())
                return
            parts.${mem::source}.${fn::set_value}(result)

        try:
            asyncio.get_running_loop().create_task(complete())
        except RuntimeError:
            parts.${mem::source}.${fn::set_error}(${fn::make_error_internal_error}())
        return parts.${mem::sink}
    parts.${mem::source}.${fn::set_value}(value)
    return parts.${mem::sink}
