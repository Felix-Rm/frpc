# Config source

`frpc_config` is the runtime contract for one endpoint. Generated APIs, the shipped connector, and the codec (unless `codec.user-defined`) all depend on it.

```yaml
files:
  frpc_config:
    ...
    user-defined: false   # emit/copy the shipped default
    # user-defined: true  # keep the file already at path/header
```

Shipped defaults:

- C++: `src/frpc/resources/cpp/frpc_config.hpp` + `frpc_config.ipp`
- Python: `src/frpc/resources/python/frpc_config.py`
- TypeScript / JavaScript: `src/frpc/resources/typescript/frpc-config.ts` (JS is compiled from that file)

---

## Codec types

| name                      | role                                |
| ------------------------- | ----------------------------------- |
| `bool_type`               | boolean                             |
| `char_type`               | text code unit                      |
| `u8_type`, `i8_type`      | signed and unsigned 8-bit integers  |
| `u16_type`, `i16_type`    | signed and unsigned 16-bit integers |
| `u32_type`, `i32_type`    | signed and unsigned 32-bit integers |
| `u64_type`, `i64_type`    | signed and unsigned 64-bit integers |
| `f32_type`, `f64_type`    | floats                              |
| `size_type`               | sizes and lengths                   |
| `string_type`             | text                                |
| `bytes_type`              | raw bytes                           |
| `list_type<T>`            | ordered sequence                    |
| `map_type<K, V>`          | key-value map                       |
| `alternative_type<Vs...>` | tagged union storage                |

### `string_type`

| method       | return value | role                                           |
| ------------ | ------------ | ---------------------------------------------- |
| `size()`     | `size_type`  | number of bytes                                |
| `data()`     | `char_type*` | pointer to the string data                     |
| `reserve(n)` | `bool_type`  | ensure capacity for `n` bytes                  |
| `resize(n)`  | `bool_type`  | set the byte count; fails if it cannot grow    |

### `bytes_type`

| method       | return value | role                                           |
| ------------ | ------------ | ---------------------------------------------- |
| `size()`     | `size_type`  | number of bytes                                |
| `data()`     | `u8_type*`   | pointer to the byte data                       |
| `reserve(n)` | `bool_type`  | ensure capacity for `n` bytes                  |
| `resize(n)`  | `bool_type`  | set the byte count; fails if it cannot grow    |

### `list_type<T>`

| name            | role                              |
| --------------- | --------------------------------- |
| `iterator_type` | nested iterator over the sequence |

| method              | return value    | role                             |
| ------------------- | --------------- | -------------------------------- |
| `size()`            | `size_type`     | number of elements               |
| `begin()` / `end()` | `iterator_type` | iteration                        |
| `push_back(v)`      | void            | append an element                |
| `reserve(n)`        | `bool_type`     | ensure capacity for `n` elements |
| `clear()`           | void            | drop all elements                |

#### `list_type<T>::iterator_type`

| method         | return value    | role                               |
| -------------- | --------------- | ---------------------------------- |
| `value()`      | `T&`            | dereference to the current element |
| `operator++()` | `iterator_type` | advance to the next element        |
| `operator!=()` | `bool_type`     | compare iterators                  |

### `map_type<K, V>`

The map handles hashing for the simple types.

| name            | role                             |
| --------------- | -------------------------------- |
| `iterator_type` | nested iterator over the entries |

| method              | return value    | role                 |
| ------------------- | --------------- | -------------------- |
| `size()`            | `size_type`     | number of entries    |
| `begin()` / `end()` | `iterator_type` | iteration            |
| `insert(k, v)`      | void            | add a key-value pair |
| `clear()`           | void            | drop all entries     |

#### `map_type<K, V>::iterator_type`

| method         | return value    | role                             |
| -------------- | --------------- | -------------------------------- |
| `key()`        | `K&`            | dereference to the current key   |
| `value()`      | `V&`            | dereference to the current value |
| `operator++()` | `iterator_type` | advance to the next entry        |
| `operator!=()` | `bool_type`     | compare iterators                |

### `alternative_type<Vs...>`

| method       | return value | role                          |
| ------------ | ------------ | ----------------------------- |
| `index()`    | `size_type`  | active variant index          |
| `value<I>()` | `Vs&`        | reference to variant `I`      |

## Error

| name         | role                                          |
| ------------ | --------------------------------------------- |
| `error_type` | comparable status value; extra fields allowed |

| function                               | return value | role                             |
| -------------------------------------- | ------------ | -------------------------------- |
| `make_error_ok()`                      | `error_type` | success                          |
| `make_error_no_pending_message_slot()` | `error_type` | no free pending slot             |
| `make_error_response_timeout()`        | `error_type` | call timed out                   |
| `make_error_msg_too_long()`            | `error_type` | buffer refused a larger length   |
| `make_error_invalid_enum()`            | `error_type` | unknown enum tag                 |
| `make_error_invalid_variant()`         | `error_type` | unknown alternative tag          |
| `make_error_invalid_call_id()`         | `error_type` | unknown call id                  |
| `make_error_incomplete()`              | `error_type` | truncated or unfinished frame    |
| `make_error_api_not_bound()`           | `error_type` | API used before connector attach |
| `make_error_buffer_busy()`             | `error_type` | message buffer still occupied    |
| `make_error_transport_error()`         | `error_type` | stream write or read failed      |
| `make_error_internal_error()`          | `error_type` | connector invariant failed       |

`make_error_ok()` must compare unequal to every other factory result used as a failure.

## Timing

| function   | return value | role                                     |
| ---------- | ------------ | ---------------------------------------- |
| `now_ms()` | `u32_type`   | monotonic millisecond clock for timeouts |

An active call stores `timeout_ms` and `started_ms`. The call expires when `timeout_ms` is nonzero and `now_ms() - started_ms` reaches that timeout. A zero timeout means the call has no timeout. The shipped connector checks pending timeouts when `receive_data` runs.

## Buffer types

| name                      | role                                                 |
| ------------------------- | ---------------------------------------------------- |
| `message_buffer_type`     | byte storage for one in-flight send or receive frame |
| `active_call_buffer_type` | storage for outstanding calls                        |

The connector keeps one message buffer and uses it for send and receive. A new outbound message may start only while that buffer is free. If `resize` refuses a larger length, the message is too large. The active call buffer holds slots for in-flight calls that expect a reply. A slot with correlation `0` is unused. `insert` reuses an unused slot or adds a slot, and fails when it cannot take another slot. Completing a call sets correlation to `0` and leaves the slot in the buffer. A no-reply call is not stored in this buffer.

### `message_buffer_type`

| name              | role                                                  |
| ----------------- | ----------------------------------------------------- |
| `view_type`       | nested mutable view into this buffer                  |
| `const_view_type` | nested read-only view; constructible from `view_type` |

| method                      | return value      | role                                                       |
| --------------------------- | ----------------- | ---------------------------------------------------------- |
| construct                   |                   | empty, or with a capacity                                  |
| `size()`                    | `size_type`       | current byte count                                         |
| `data()`                    | `u8_type*`        | mutable / const byte access                                |
| `clear()`                   | void              | drop all bytes                                             |
| `resize(n)`                 | `bool_type`       | set the byte count; fails if the buffer cannot grow to `n` |
| `reserve(n)`                | `bool_type`       | ensure capacity                                            |
| `view(offset, count)`       | `view_type`       | mutable view over a byte range                             |
| `const_view(offset, count)` | `const_view_type` | read-only view over a byte range                           |

#### `message_buffer_type::view_type`

| method                  | return value | role                               |
| ----------------------- | ------------ | ---------------------------------- |
| `size()`                | `size_type`  | bytes in the view                  |
| `empty()`               | `bool_type`  | `size() == 0`                      |
| `operator[](i)`         | `u8_type&`   | byte at `i`                        |
| `data()`                | `u8_type*`   | start of the view                  |
| `subview(start)`        | `view_type`  | view from `start` to the end       |
| `subview(start, count)` | `view_type`  | view of `count` bytes from `start` |

#### `message_buffer_type::const_view_type`

| method                     | return value      | role                               |
| -------------------------- | ----------------- | ---------------------------------- |
| construct from `view_type` |                   | read-only view of a mutable view   |
| `size()`                   | `size_type`       | bytes in the view                  |
| `empty()`                  | `bool_type`       | `size() == 0`                      |
| `operator[](i)`            | `u8_type const&`  | byte at `i`                        |
| `data()`                   | `u8_type const*`  | start of the view                  |
| `subview(start)`           | `const_view_type` | view from `start` to the end       |
| `subview(start, count)`    | `const_view_type` | view of `count` bytes from `start` |

A codec cursor may advance by replacing the view with a subview, or by an equivalent in-place `advance`.

### `active_call_buffer_type`

| name            | role                                         |
| --------------- | -------------------------------------------- |
| `element_type`  | nested message slot for one outstanding call |
| `iterator_type` | nested iterator over slots                   |

| method              | return value    | role                                                                  |
| ------------------- | --------------- | --------------------------------------------------------------------- |
| `size()`            | `size_type`     | number of slots whose correlation is not `0`                          |
| `insert(slot)`      | `bool_type`     | reuse an unused slot or add a slot; fails when it cannot take another |
| `begin()` / `end()` | `iterator_type` | visit every slot                                                      |

#### `active_call_buffer_type::iterator_type`

| method         | return value    | role                            |
| -------------- | --------------- | ------------------------------- |
| `value()`      | `element_type&` | dereference to the current slot |
| `operator++()` | `iterator_type` | advance to the next slot        |
| `operator!=()` | `bool_type`     | compare iterators               |

#### `active_call_buffer_type::element_type`

| field         | type                 | role                                   |
| ------------- | -------------------- | -------------------------------------- |
| `correlation` | `u16_type`           | call correlation id; `0` means unused  |
| `source`      | `result_source_type` | provides the reply value for this call |
| `timeout_ms`  | `u32_type`           | timeout duration; zero means none      |
| `started_ms`  | `u32_type`           | `now_ms()` when the call was created   |

## Result types

| name                    | role                                               |
| ----------------------- | -------------------------------------------------- |
| `result_source_type<T>` | linked provider that supplies the completion value |
| `result_sink_type<T>`   | caller-side handle that receives the completion    |
| `result_parts<T>`       | linked `sink` and `source` pair                    |

| function           | return value      | role                 |
| ------------------ | ----------------- | -------------------- |
| `make_result<T>()` | `result_parts<T>` | create a linked pair |

A call, and each stream write or read, completes through that linked pair. `result_source_type<T>` is templated so `set_value` accepts that call's `T`. The call is the outside trigger. If a write or read suspends, the transport resumes it, and the connector retries until every byte of that frame has been sent or received.

### `result_sink_type<T>`

| method          | return value | role                          |
| --------------- | ------------ | ----------------------------- |
| `on_result(fn)` | void         | register the success callback |
| `on_error(fn)`  | void         | register the error callback   |

`on_result` and `on_error` fire immediately if the operation already completed.

### `result_source_type<T>`

| method           | return value | role                          |
| ---------------- | ------------ | ----------------------------- |
| `set_value()`    | void         | complete a `void` result      |
| `set_value(v)`   | void         | complete with a `T` value     |
| `set_error(err)` | void         | complete with an `error_type` |

First completion wins.

---

## Language deviations

### C++

| name                 | role                                                                                               |
| -------------------- | -------------------------------------------------------------------------------------------------- |
| `function_type<Sig>` | callable with signature `Sig`; binds a function pointer, or an object pointer and a member pointer |

| function                   | return value | role                                                               |
| -------------------------- | ------------ | ------------------------------------------------------------------ |
| `move(v)`                  | `T&&`        | alias used directly to move                                        |
| `forward(v)`               | `T&&`        | alias used directly to forward                                     |
| `copy_bytes(dest, src, n)` | void         | copy `n` bytes from `src` to `dest`; may use `memcpy` or `memmove` |

### Python

Size uses `len()`. A list iterates as its elements. A map iterates as iterator objects: `next()` yields the current iterator, and `StopIteration` ends the walk. Views provide `advance(n)` to move the cursor in place. `alternative_type` passes the variant index as a runtime argument: `value(i)`. `make_result()` has no type parameter; the result type comes from the assignment.

### TypeScript / JavaScript

A list iterates as its elements. A map iterates as iterator objects: `next()` returns `{ value, done }`. View bytes use `get(i)` / `set(i, v)`, and views provide `advance(n)` to move the cursor in place. `alternative_type` passes the variant index as a runtime argument: `value(i)`.
