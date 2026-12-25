#pragma once

#include <chrono>
#include <cstring>
#include <functional>
#include <new>

namespace ${namespace} {

// Codec types

template <typename K>
${typ::size_type} map_key_hash::operator()(K const& key) const noexcept {
  if constexpr (std::is_same_v<K, ${typ::string_type}>) {
    return std::hash<std::string>{}(key);
  } else if constexpr (std::is_same_v<K, ${typ::bytes_type}>) {
    ${typ::size_type} hash = 1469598103934665603ull;
    for (${typ::u8_type} byte : key) {
      hash ^= byte;
      hash *= 1099511628211ull;
    }
    return hash;
  } else {
    return std::hash<K>{}(key);
  }
}

constexpr ${typ::size_type} ${fn::string_size}(${typ::string_type} const& self) { return self.size(); }

constexpr ${typ::char_type}* ${fn::string_data}(${typ::string_type}& self) { return self.data(); }

constexpr ${typ::char_type} const* ${fn::string_data}(${typ::string_type} const& self) { return self.data(); }

constexpr ${typ::bool_type} ${fn::string_reserve}(${typ::string_type}& self, ${typ::size_type} n) {
  try {
    self.reserve(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

constexpr ${typ::bool_type} ${fn::string_resize}(${typ::string_type}& self, ${typ::size_type} n) {
  try {
    self.resize(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

constexpr ${typ::size_type} ${fn::bytes_size}(${typ::bytes_type} const& self) { return self.size(); }

constexpr ${typ::u8_type}* ${fn::bytes_data}(${typ::bytes_type}& self) { return self.data(); }

constexpr ${typ::u8_type} const* ${fn::bytes_data}(${typ::bytes_type} const& self) { return self.data(); }

constexpr ${typ::bool_type} ${fn::bytes_reserve}(${typ::bytes_type}& self, ${typ::size_type} n) {
  try {
    self.reserve(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

constexpr ${typ::bool_type} ${fn::bytes_resize}(${typ::bytes_type}& self, ${typ::size_type} n) {
  try {
    self.resize(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

template <typename T>
constexpr ${typ::size_type} ${fn::list_size}(${typ::list_type}<T> const& self) {
  return self.size();
}

template <typename T>
constexpr auto ${fn::list_begin}(${typ::list_type}<T>& self) {
  return self.begin();
}

template <typename T>
constexpr auto ${fn::list_begin}(${typ::list_type}<T> const& self) {
  return self.begin();
}

template <typename T>
constexpr auto ${fn::list_end}(${typ::list_type}<T>& self) {
  return self.end();
}

template <typename T>
constexpr auto ${fn::list_end}(${typ::list_type}<T> const& self) {
  return self.end();
}

template <typename T>
constexpr void ${fn::list_push_back}(${typ::list_type}<T>& self, T value) {
  self.push_back(${namespace}::${fn::move}(value));
}

template <typename T>
constexpr ${typ::bool_type} ${fn::list_reserve}(${typ::list_type}<T>& self, ${typ::size_type} n) {
  try {
    self.reserve(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

template <typename T>
constexpr void ${fn::list_clear}(${typ::list_type}<T>& self) {
  self.clear();
}

template <typename It>
constexpr decltype(auto) ${fn::list_iterator_value}(It& self) {
  return *self;
}

template <typename It>
constexpr It ${fn::list_iterator_next}(It self) {
  ++self;
  return self;
}

template <typename It>
constexpr ${typ::bool_type} ${fn::list_iterator_ne}(It const& self, It const& other) {
  return self != other;
}

template <typename K, typename V>
${typ::size_type} ${fn::map_size}(${typ::map_type}<K, V> const& self) {
  return self.size();
}

template <typename K, typename V>
auto ${fn::map_begin}(${typ::map_type}<K, V>& self) {
  return self.begin();
}

template <typename K, typename V>
auto ${fn::map_begin}(${typ::map_type}<K, V> const& self) {
  return self.begin();
}

template <typename K, typename V>
auto ${fn::map_end}(${typ::map_type}<K, V>& self) {
  return self.end();
}

template <typename K, typename V>
auto ${fn::map_end}(${typ::map_type}<K, V> const& self) {
  return self.end();
}

template <typename K, typename V>
void ${fn::map_insert}(${typ::map_type}<K, V>& self, K key, V value) {
  self.insert_or_assign(${namespace}::${fn::move}(key), ${namespace}::${fn::move}(value));
}

template <typename K, typename V>
void ${fn::map_clear}(${typ::map_type}<K, V>& self) {
  self.clear();
}

template <typename It>
decltype(auto) ${fn::map_iterator_key}(It& self) {
  return self->first;
}

template <typename It>
decltype(auto) ${fn::map_iterator_value}(It& self) {
  return self->second;
}

template <typename It>
It ${fn::map_iterator_next}(It self) {
  ++self;
  return self;
}

template <typename It>
${typ::bool_type} ${fn::map_iterator_ne}(It const& self, It const& other) {
  return self != other;
}

template <typename T>
${typ::size_type} ${fn::set_size}(${typ::set_type}<T> const& self) {
  return self.size();
}

template <typename T>
auto ${fn::set_begin}(${typ::set_type}<T>& self) {
  return self.begin();
}

template <typename T>
auto ${fn::set_begin}(${typ::set_type}<T> const& self) {
  return self.begin();
}

template <typename T>
auto ${fn::set_end}(${typ::set_type}<T>& self) {
  return self.end();
}

template <typename T>
auto ${fn::set_end}(${typ::set_type}<T> const& self) {
  return self.end();
}

template <typename T>
void ${fn::set_insert}(${typ::set_type}<T>& self, T value) {
  self.insert(${namespace}::${fn::move}(value));
}

template <typename T>
${typ::bool_type} ${fn::set_reserve}(${typ::set_type}<T>& self, ${typ::size_type} n) {
  try {
    self.reserve(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

template <typename T>
void ${fn::set_clear}(${typ::set_type}<T>& self) {
  self.clear();
}

template <typename It>
decltype(auto) ${fn::set_iterator_value}(It& self) {
  return *self;
}

template <typename It>
It ${fn::set_iterator_next}(It self) {
  ++self;
  return self;
}

template <typename It>
${typ::bool_type} ${fn::set_iterator_ne}(It const& self, It const& other) {
  return self != other;
}

template <typename... Vs>
constexpr ${typ::size_type} ${fn::alternative_index}(${typ::alternative_type}<Vs...> const& self) {
  return self.index();
}

template <${typ::size_type} I, typename... Vs>
constexpr decltype(auto) ${fn::alternative_value}(${typ::alternative_type}<Vs...>& self) {
  return std::get<I>(self);
}

template <${typ::size_type} I, typename... Vs>
constexpr decltype(auto) ${fn::alternative_value}(${typ::alternative_type}<Vs...> const& self) {
  return std::get<I>(self);
}

template <typename Alt, ${typ::size_type} I, typename V>
constexpr void ${fn::emplace_alternative}(Alt& self, ${typ::size_type} index, V&& value) {
  if constexpr (I < std::variant_size_v<Alt>) {
    if (index == I) {
      if constexpr (std::is_constructible_v<std::variant_alternative_t<I, Alt>, V>) {
        self.template emplace<I>(${namespace}::${fn::forward}<V>(value));
      }
    } else {
      ${fn::emplace_alternative}<Alt, I + 1>(self, index, ${namespace}::${fn::forward}<V>(value));
    }
  } else {
    static_cast<void>(self);
    static_cast<void>(index);
    static_cast<void>(value);
  }
}

template <typename Alt, typename V>
constexpr Alt ${fn::make_alternative}(${typ::size_type} index, V&& value) {
  Alt self{};
  ${fn::emplace_alternative}<Alt, 0>(self, index, ${namespace}::${fn::forward}<V>(value));
  return self;
}

// C++

template <typename T>
constexpr decltype(auto) ${fn::move}(T&& value) noexcept {
  return std::move(value);
}

template <typename T>
constexpr T&& ${fn::forward}(std::remove_reference_t<T>& value) noexcept {
  return std::forward<T>(value);
}

constexpr void ${fn::copy_bytes}(void* dest, void const* src, ${typ::size_type} n) {
  std::memmove(dest, src, n);
}

template <typename Object, typename Class, typename R, typename... Args>
  requires(std::is_base_of_v<Class, Object>)
${typ::function_type}<R(Args...)> ${fn::make_function}(Object& object, R (Class::*target)(Args...)) {
  return [held = std::ref(object), target](Args... args) -> R {
    return (held.get().*target)(${namespace}::${fn::forward}<Args>(args)...);
  };
}

// Error

constexpr ${cls::error_type} ${fn::make_error_ok}() { return ${cls::error_type}::${enm::ok}; }
constexpr ${cls::error_type} ${fn::make_error_no_pending_message_slot}() { return ${cls::error_type}::${enm::no_pending_message_slot}; }
constexpr ${cls::error_type} ${fn::make_error_response_timeout}() { return ${cls::error_type}::${enm::response_timeout}; }
constexpr ${cls::error_type} ${fn::make_error_msg_too_long}() { return ${cls::error_type}::${enm::msg_too_long}; }
constexpr ${cls::error_type} ${fn::make_error_invalid_enum}() { return ${cls::error_type}::${enm::invalid_enum}; }
constexpr ${cls::error_type} ${fn::make_error_invalid_variant}() { return ${cls::error_type}::${enm::invalid_variant}; }
constexpr ${cls::error_type} ${fn::make_error_invalid_call_id}() { return ${cls::error_type}::${enm::invalid_call_id}; }
constexpr ${cls::error_type} ${fn::make_error_incomplete}() { return ${cls::error_type}::${enm::incomplete}; }
constexpr ${cls::error_type} ${fn::make_error_api_not_bound}() { return ${cls::error_type}::${enm::api_not_bound}; }
constexpr ${cls::error_type} ${fn::make_error_buffer_busy}() { return ${cls::error_type}::${enm::buffer_busy}; }
constexpr ${cls::error_type} ${fn::make_error_transport_error}() { return ${cls::error_type}::${enm::transport_error}; }
constexpr ${cls::error_type} ${fn::make_error_internal_error}() { return ${cls::error_type}::${enm::internal_error}; }

// Timing

inline ${typ::u32_type} ${fn::now_ms}() {
  auto const ticks = std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::steady_clock::now().time_since_epoch());
  return static_cast<${typ::u32_type}>(ticks.count());
}

constexpr ${cls::message_buffer_type}::${cls::view_type}::${cls::view_type}(${cls::message_buffer_type}& buffer, ${typ::size_type} offset, ${typ::size_type} size)
    : ${mem::owner}(&buffer), ${mem::offset}(offset), ${mem::length}(size) {}

constexpr ${typ::u8_type}* ${cls::message_buffer_type}::${cls::view_type}::data() const {
  return ${mem::owner}->data() + ${mem::offset};
}

constexpr ${typ::size_type} ${cls::message_buffer_type}::${cls::view_type}::size() const { return ${mem::length}; }

constexpr ${typ::bool_type} ${cls::message_buffer_type}::${cls::view_type}::empty() const { return ${mem::length} == 0; }

constexpr ${typ::u8_type}& ${cls::message_buffer_type}::${cls::view_type}::operator[](${typ::size_type} i) const {
  return data()[i];
}

constexpr ${cls::message_buffer_type}::${cls::view_type} ${cls::message_buffer_type}::${cls::view_type}::subview(${typ::size_type} start) const {
  ${typ::size_type} off = start > ${mem::length} ? ${mem::length} : start;
  return ${cls::view_type}{*${mem::owner}, ${mem::offset} + off, ${mem::length} - off};
}

constexpr ${cls::message_buffer_type}::${cls::view_type} ${cls::message_buffer_type}::${cls::view_type}::subview(${typ::size_type} start, ${typ::size_type} count) const {
  ${typ::size_type} off = start > ${mem::length} ? ${mem::length} : start;
  ${typ::size_type} avail = ${mem::length} - off;
  ${typ::size_type} n = count > avail ? avail : count;
  return ${cls::view_type}{*${mem::owner}, ${mem::offset} + off, n};
}

constexpr ${cls::message_buffer_type}::${cls::const_view_type}::${cls::const_view_type}(${cls::view_type} other)
    : ${mem::owner}(other.${mem::owner}), ${mem::offset}(other.${mem::offset}), ${mem::length}(other.${mem::length}) {}

constexpr ${cls::message_buffer_type}::${cls::const_view_type}::${cls::const_view_type}(${cls::message_buffer_type} const& buffer, ${typ::size_type} offset, ${typ::size_type} size)
    : ${mem::owner}(&buffer), ${mem::offset}(offset), ${mem::length}(size) {}

constexpr ${typ::u8_type} const* ${cls::message_buffer_type}::${cls::const_view_type}::data() const {
  return ${mem::owner}->data() + ${mem::offset};
}

constexpr ${typ::size_type} ${cls::message_buffer_type}::${cls::const_view_type}::size() const {
  return ${mem::length};
}

constexpr ${typ::bool_type} ${cls::message_buffer_type}::${cls::const_view_type}::empty() const {
  return ${mem::length} == 0;
}

constexpr ${typ::u8_type} const& ${cls::message_buffer_type}::${cls::const_view_type}::operator[](${typ::size_type} i) const {
  return data()[i];
}

constexpr ${cls::message_buffer_type}::${cls::const_view_type} ${cls::message_buffer_type}::${cls::const_view_type}::subview(${typ::size_type} start) const {
  ${typ::size_type} off = start > ${mem::length} ? ${mem::length} : start;
  return ${cls::const_view_type}{*${mem::owner}, ${mem::offset} + off, ${mem::length} - off};
}

constexpr ${cls::message_buffer_type}::${cls::const_view_type} ${cls::message_buffer_type}::${cls::const_view_type}::subview(${typ::size_type} start, ${typ::size_type} count) const {
  ${typ::size_type} off = start > ${mem::length} ? ${mem::length} : start;
  ${typ::size_type} avail = ${mem::length} - off;
  ${typ::size_type} n = count > avail ? avail : count;
  return ${cls::const_view_type}{*${mem::owner}, ${mem::offset} + off, n};
}

inline ${cls::message_buffer_type}::${cls::message_buffer_type}() = default;

inline ${cls::message_buffer_type}::${cls::message_buffer_type}(${typ::size_type} capacity) {
  ${mem::storage}.reserve(capacity);
}

inline ${typ::u8_type}* ${cls::message_buffer_type}::data() { return ${mem::storage}.data(); }

inline ${typ::u8_type} const* ${cls::message_buffer_type}::data() const { return ${mem::storage}.data(); }

inline ${typ::size_type} ${cls::message_buffer_type}::size() const { return ${mem::storage}.size(); }

inline void ${cls::message_buffer_type}::clear() { ${mem::storage}.clear(); }

inline ${typ::bool_type} ${cls::message_buffer_type}::resize(${typ::size_type} n) {
  try {
    ${mem::storage}.resize(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

inline ${typ::bool_type} ${cls::message_buffer_type}::reserve(${typ::size_type} n) {
  try {
    ${mem::storage}.reserve(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

inline ${cls::message_buffer_type}::${cls::view_type} ${cls::message_buffer_type}::view(${typ::size_type} offset, ${typ::size_type} count) {
  ${typ::size_type} off = offset > size() ? size() : offset;
  ${typ::size_type} avail = size() - off;
  ${typ::size_type} n = count > avail ? avail : count;
  return ${cls::view_type}{*this, off, n};
}

inline ${cls::message_buffer_type}::${cls::const_view_type} ${cls::message_buffer_type}::const_view(${typ::size_type} offset, ${typ::size_type} count) const {
  ${typ::size_type} off = offset > size() ? size() : offset;
  ${typ::size_type} avail = size() - off;
  ${typ::size_type} n = count > avail ? avail : count;
  return ${cls::const_view_type}{*this, off, n};
}

inline void ${cls::result_source_handle}::${fn::reset}() {
  if (${mem::destroy_fn} != nullptr) ${mem::destroy_fn}(${mem::storage});
  ${mem::destroy_fn} = nullptr;
  ${mem::move_fn} = nullptr;
  ${mem::set_error_fn} = nullptr;
}

template <typename T>
inline ${cls::result_source_handle}::${cls::result_source_handle}(${cls::result_source_type}<T>&& source) {
  static_assert(sizeof(${cls::result_source_type}<T>) <= sizeof(${mem::storage}));
  static_assert(alignof(${cls::result_source_type}<T>) <= alignof(void*));
  new (${mem::storage}) ${cls::result_source_type}<T>(${namespace}::${fn::move}(source));
  ${mem::destroy_fn} = [](void* ptr) { static_cast<${cls::result_source_type}<T>*>(ptr)->~${cls::result_source_type}<T>(); };
  ${mem::move_fn} = [](void* dst, void* src) {
    new (dst) ${cls::result_source_type}<T>(${namespace}::${fn::move}(*static_cast<${cls::result_source_type}<T>*>(src)));
    static_cast<${cls::result_source_type}<T>*>(src)->~${cls::result_source_type}<T>();
  };
  ${mem::set_error_fn} = [](void* ptr, ${cls::error_type} err) { static_cast<${cls::result_source_type}<T>*>(ptr)->${fn::set_error}(err); };
}

inline ${cls::result_source_handle}::${cls::result_source_handle}(${cls::result_source_handle}&& other) noexcept
    : ${mem::destroy_fn}(other.${mem::destroy_fn}),
      ${mem::move_fn}(other.${mem::move_fn}),
      ${mem::set_error_fn}(other.${mem::set_error_fn}) {
  if (${mem::move_fn} != nullptr) ${mem::move_fn}(${mem::storage}, other.${mem::storage});
  other.${mem::destroy_fn} = nullptr;
  other.${mem::move_fn} = nullptr;
  other.${mem::set_error_fn} = nullptr;
}

inline ${cls::result_source_handle}& ${cls::result_source_handle}::operator=(${cls::result_source_handle}&& other) noexcept {
  if (this == &other) return *this;
  ${fn::reset}();
  ${mem::destroy_fn} = other.${mem::destroy_fn};
  ${mem::move_fn} = other.${mem::move_fn};
  ${mem::set_error_fn} = other.${mem::set_error_fn};
  if (${mem::move_fn} != nullptr) ${mem::move_fn}(${mem::storage}, other.${mem::storage});
  other.${mem::destroy_fn} = nullptr;
  other.${mem::move_fn} = nullptr;
  other.${mem::set_error_fn} = nullptr;
  return *this;
}

inline ${cls::result_source_handle}::~${cls::result_source_handle}() { ${fn::reset}(); }

template <typename T>
inline void ${cls::result_source_handle}::${fn::set_value}(T const& value) {
  if (${mem::destroy_fn} != nullptr) static_cast<${cls::result_source_type}<T>*>(static_cast<void*>(${mem::storage}))->${fn::set_value}(value);
}

inline void ${cls::result_source_handle}::${fn::set_value}() {
  if (${mem::destroy_fn} != nullptr) static_cast<${cls::result_source_type}<void>*>(static_cast<void*>(${mem::storage}))->${fn::set_value}();
}

inline void ${cls::result_source_handle}::${fn::set_error}(${cls::error_type} err) {
  if (${mem::set_error_fn} != nullptr) ${mem::set_error_fn}(${mem::storage}, err);
}

template <typename T>
inline ${cls::result_source_type}<T>::${cls::result_source_type}(${cls::result_source_type}&& other) noexcept : ${mem::sink}(other.${mem::sink}) {
  other.${mem::sink} = nullptr;
  ${fn::relink}();
}

template <typename T>
inline ${cls::result_source_type}<T>& ${cls::result_source_type}<T>::operator=(${cls::result_source_type}&& other) noexcept {
  if (this == &other) return *this;
  if (${mem::sink} != nullptr) ${mem::sink}->${mem::source} = nullptr;
  ${mem::sink} = other.${mem::sink};
  other.${mem::sink} = nullptr;
  ${fn::relink}();
  return *this;
}

template <typename T>
inline ${cls::result_source_type}<T>::~${cls::result_source_type}() {
  if (${mem::sink} != nullptr) ${mem::sink}->${mem::source} = nullptr;
}

template <typename T>
inline void ${cls::result_source_type}<T>::${fn::relink}() {
  if (${mem::sink} != nullptr) ${mem::sink}->${mem::source} = this;
}

template <typename T>
inline void ${cls::result_source_type}<T>::${fn::set_value}(T const& value) {
  if (${mem::sink} != nullptr) ${mem::sink}->${fn::set_value}(value);
}

template <typename T>
inline void ${cls::result_source_type}<T>::${fn::set_error}(${cls::error_type} err) {
  if (${mem::sink} != nullptr) ${mem::sink}->${fn::set_error}(err);
}

inline ${cls::result_source_type}<void>::${cls::result_source_type}(${cls::result_source_type}&& other) noexcept : ${mem::sink}(other.${mem::sink}) {
  other.${mem::sink} = nullptr;
  ${fn::relink}();
}

inline ${cls::result_source_type}<void>& ${cls::result_source_type}<void>::operator=(${cls::result_source_type}&& other) noexcept {
  if (this == &other) return *this;
  if (${mem::sink} != nullptr) ${mem::sink}->${mem::source} = nullptr;
  ${mem::sink} = other.${mem::sink};
  other.${mem::sink} = nullptr;
  ${fn::relink}();
  return *this;
}

inline ${cls::result_source_type}<void>::~${cls::result_source_type}() {
  if (${mem::sink} != nullptr) ${mem::sink}->${mem::source} = nullptr;
}

inline void ${cls::result_source_type}<void>::${fn::relink}() {
  if (${mem::sink} != nullptr) ${mem::sink}->${mem::source} = this;
}

inline void ${cls::result_source_type}<void>::${fn::set_value}() {
  if (${mem::sink} != nullptr) ${mem::sink}->${fn::set_value}();
}

inline void ${cls::result_source_type}<void>::${fn::set_error}(${cls::error_type} err) {
  if (${mem::sink} != nullptr) ${mem::sink}->${fn::set_error}(err);
}

template <typename T>
inline ${cls::result_sink_type}<T>::${cls::result_sink_type}() = default;

template <typename T>
inline ${cls::result_sink_type}<T>::${cls::result_sink_type}(${cls::result_sink_type}&& other) noexcept
    : ${mem::source}(other.${mem::source}),
      ${mem::result_fn}(std::move(other.${mem::result_fn})),
      ${mem::error_fn}(std::move(other.${mem::error_fn})),
      ${mem::state}(${namespace}::${fn::move}(other.${mem::state})),
      ${mem::awaiter}(other.${mem::awaiter}) {
  other.${mem::source} = nullptr;
  other.${mem::awaiter} = {};
  ${fn::relink}();
}

template <typename T>
inline ${cls::result_sink_type}<T>& ${cls::result_sink_type}<T>::operator=(${cls::result_sink_type}&& other) noexcept {
  if (this == &other) return *this;
  if (${mem::source} != nullptr) ${mem::source}->${mem::sink} = nullptr;
  ${mem::source} = other.${mem::source};
  ${mem::result_fn} = std::move(other.${mem::result_fn});
  ${mem::error_fn} = std::move(other.${mem::error_fn});
  ${mem::state} = ${namespace}::${fn::move}(other.${mem::state});
  ${mem::awaiter} = other.${mem::awaiter};
  other.${mem::source} = nullptr;
  other.${mem::awaiter} = {};
  ${fn::relink}();
  return *this;
}

template <typename T>
inline ${cls::result_sink_type}<T>::~${cls::result_sink_type}() {
  if (${mem::source} != nullptr) ${mem::source}->${mem::sink} = nullptr;
}

template <typename T>
inline void ${cls::result_sink_type}<T>::${fn::relink}() {
  if (${mem::source} != nullptr) ${mem::source}->${mem::sink} = this;
}

template <typename T>
inline ${cls::result_parts}<T> ${fn::make_result}() {
  ${cls::result_parts}<T> parts;
  parts.${mem::sink}.${mem::source} = &parts.${mem::source};
  parts.${mem::source}.${mem::sink} = &parts.${mem::sink};
  return parts;
}

template <typename T>
void ${cls::result_sink_type}<T>::${fn::on_result}(${typ::result_fn_type} fn) {
  ${mem::result_fn} = std::move(fn);
  if (${fn::alternative_index}(${mem::state}) == 1) {
    if (${mem::result_fn}) ${mem::result_fn}(${fn::alternative_value}<1>(${mem::state}));
  }
}

template <typename T>
void ${cls::result_sink_type}<T>::${fn::on_error}(${typ::error_fn_type} fn) {
  ${mem::error_fn} = std::move(fn);
  if (${fn::alternative_index}(${mem::state}) == 2) {
    if (${mem::error_fn}) ${mem::error_fn}(${fn::alternative_value}<2>(${mem::state}));
  }
}

template <typename T>
void ${cls::result_sink_type}<T>::${fn::set_value}(T const& value) {
  ${mem::state} = value;
  if (${mem::result_fn}) ${mem::result_fn}(value);
  ${fn::resume_awaiter}();
}

template <typename T>
void ${cls::result_sink_type}<T>::${fn::set_error}(${cls::error_type} err) {
  ${mem::state} = err;
  if (${mem::error_fn}) ${mem::error_fn}(err);
  ${fn::resume_awaiter}();
}

template <typename T>
${typ::bool_type} ${cls::result_sink_type}<T>::await_ready() const noexcept {
  return ${fn::alternative_index}(${mem::state}) != 0;
}

template <typename T>
${typ::bool_type} ${cls::result_sink_type}<T>::await_suspend(std::coroutine_handle<> handle) {
  ${mem::awaiter} = handle;
  if (await_ready()) {
    ${mem::awaiter} = {};
    return false;
  }
  return true;
}

template <typename T>
T ${cls::result_sink_type}<T>::await_resume() const {
  if (${fn::alternative_index}(${mem::state}) == 2) throw ${fn::alternative_value}<2>(${mem::state});
  return ${fn::alternative_value}<1>(${mem::state});
}

template <typename T>
void ${cls::result_sink_type}<T>::${fn::resume_awaiter}() {
  if (!${mem::awaiter}) return;
  std::coroutine_handle<> handle = ${mem::awaiter};
  ${mem::awaiter} = {};
  handle.resume();
}

inline ${cls::result_sink_type}<void>::${cls::result_sink_type}() = default;

inline ${cls::result_sink_type}<void>::${cls::result_sink_type}(${cls::result_sink_type}&& other) noexcept
    : ${mem::source}(other.${mem::source}),
      ${mem::result_fn}(std::move(other.${mem::result_fn})),
      ${mem::error_fn}(std::move(other.${mem::error_fn})),
      ${mem::state}(${namespace}::${fn::move}(other.${mem::state})),
      ${mem::awaiter}(other.${mem::awaiter}) {
  other.${mem::source} = nullptr;
  other.${mem::awaiter} = {};
  ${fn::relink}();
}

inline ${cls::result_sink_type}<void>& ${cls::result_sink_type}<void>::operator=(${cls::result_sink_type}&& other) noexcept {
  if (this == &other) return *this;
  if (${mem::source} != nullptr) ${mem::source}->${mem::sink} = nullptr;
  ${mem::source} = other.${mem::source};
  ${mem::result_fn} = std::move(other.${mem::result_fn});
  ${mem::error_fn} = std::move(other.${mem::error_fn});
  ${mem::state} = ${namespace}::${fn::move}(other.${mem::state});
  ${mem::awaiter} = other.${mem::awaiter};
  other.${mem::source} = nullptr;
  other.${mem::awaiter} = {};
  ${fn::relink}();
  return *this;
}

inline ${cls::result_sink_type}<void>::~${cls::result_sink_type}() {
  if (${mem::source} != nullptr) ${mem::source}->${mem::sink} = nullptr;
}

inline void ${cls::result_sink_type}<void>::${fn::relink}() {
  if (${mem::source} != nullptr) ${mem::source}->${mem::sink} = this;
}

inline void ${cls::result_sink_type}<void>::${fn::on_result}(${typ::result_fn_type} fn) {
  ${mem::result_fn} = std::move(fn);
  if (${fn::alternative_index}(${mem::state}) == 1) {
    if (${mem::result_fn}) ${mem::result_fn}();
  }
}

inline void ${cls::result_sink_type}<void>::${fn::on_error}(${typ::error_fn_type} fn) {
  ${mem::error_fn} = std::move(fn);
  if (${fn::alternative_index}(${mem::state}) == 2) {
    if (${mem::error_fn}) ${mem::error_fn}(${fn::alternative_value}<2>(${mem::state}));
  }
}

inline void ${cls::result_sink_type}<void>::${fn::set_value}() {
  ${mem::state} = ${cls::result_ok}{};
  if (${mem::result_fn}) ${mem::result_fn}();
  ${fn::resume_awaiter}();
}

inline void ${cls::result_sink_type}<void>::${fn::set_error}(${cls::error_type} err) {
  ${mem::state} = err;
  if (${mem::error_fn}) ${mem::error_fn}(err);
  ${fn::resume_awaiter}();
}

inline ${typ::bool_type} ${cls::result_sink_type}<void>::await_ready() const noexcept {
  return ${fn::alternative_index}(${mem::state}) != 0;
}

inline ${typ::bool_type} ${cls::result_sink_type}<void>::await_suspend(std::coroutine_handle<> handle) {
  ${mem::awaiter} = handle;
  if (await_ready()) {
    ${mem::awaiter} = {};
    return false;
  }
  return true;
}

inline void ${cls::result_sink_type}<void>::await_resume() const {
  if (${fn::alternative_index}(${mem::state}) == 2) throw ${fn::alternative_value}<2>(${mem::state});
}

inline void ${cls::result_sink_type}<void>::${fn::resume_awaiter}() {
  if (!${mem::awaiter}) return;
  std::coroutine_handle<> handle = ${mem::awaiter};
  ${mem::awaiter} = {};
  handle.resume();
}

inline ${cls::active_call_buffer_type}::${typ::iterator_type}::${typ::iterator_type}(${cls::element_type}* ptr) : ${mem::ptr}(ptr) {}

inline ${cls::active_call_buffer_type}::${cls::element_type}& ${cls::active_call_buffer_type}::${typ::iterator_type}::value() const {
  return *${mem::ptr};
}

inline ${cls::active_call_buffer_type}::${typ::iterator_type} ${cls::active_call_buffer_type}::${typ::iterator_type}::operator++() {
  ++${mem::ptr};
  return *this;
}

inline ${typ::bool_type} ${cls::active_call_buffer_type}::${typ::iterator_type}::operator!=(${typ::iterator_type} other) const {
  return ${mem::ptr} != other.${mem::ptr};
}

inline ${typ::size_type} ${cls::active_call_buffer_type}::size() const {
  ${typ::size_type} count = 0;
  for (${typ::size_type} i = 0; i < ${mem::slots}.size(); ++i) {
    if (${mem::slots}[i].${mem::correlation} != 0) ++count;
  }
  return count;
}

inline ${typ::bool_type} ${cls::active_call_buffer_type}::insert(${cls::element_type} element) {
  for (${typ::size_type} i = 0; i < ${mem::slots}.size(); ++i) {
    if (${mem::slots}[i].${mem::correlation} == 0) {
      ${mem::slots}[i] = ${namespace}::${fn::move}(element);
      return true;
    }
  }
  try {
    ${mem::slots}.reserve(${mem::slots}.size() + 1);
  } catch (std::bad_alloc const&) {
    element.${mem::source}.${fn::set_error}(${fn::make_error_no_pending_message_slot}());
    return false;
  }
  ${mem::slots}.push_back(${namespace}::${fn::move}(element));
  return true;
}

inline ${cls::active_call_buffer_type}::${typ::iterator_type} ${cls::active_call_buffer_type}::begin() {
  return ${typ::iterator_type}{${mem::slots}.data()};
}

inline ${cls::active_call_buffer_type}::${typ::iterator_type} ${cls::active_call_buffer_type}::end() {
  return ${typ::iterator_type}{${mem::slots}.data() + ${mem::slots}.size()};
}

template <typename T>
struct result_await_task {
  struct promise_type {
    result_await_task get_return_object() { return {}; }
    std::suspend_never initial_suspend() noexcept { return {}; }
    std::suspend_never final_suspend() noexcept { return {}; }
    void return_void() {}
    void unhandled_exception() {}
  };
};

template <typename T>
result_await_task<T> complete_awaitable(${cls::result_source_type}<T> source, auto awaitable) {
  try {
    if constexpr (std::is_void_v<T>) {
      co_await ${namespace}::${fn::move}(awaitable);
      source.${fn::set_value}();
    } else {
      source.${fn::set_value}(co_await ${namespace}::${fn::move}(awaitable));
    }
  } catch (${cls::error_type} err) {
    source.${fn::set_error}(err);
  } catch (...) {
    source.${fn::set_error}(${fn::make_error_internal_error}());
  }
}

template <typename T>
${cls::native_async_type}<T>::${cls::native_async_type}(${cls::result_sink_type}<T> sink) : ${mem::sink}(${namespace}::${fn::move}(sink)) {}

template <typename T>
${cls::result_sink_type}<T> ${cls::native_async_type}<T>::${fn::release}() {
  return ${namespace}::${fn::move}(${mem::sink});
}

template <typename T>
${typ::bool_type} ${cls::native_async_type}<T>::await_ready() const noexcept {
  return ${mem::sink}.await_ready();
}

template <typename T>
${typ::bool_type} ${cls::native_async_type}<T>::await_suspend(std::coroutine_handle<> handle) {
  return ${mem::sink}.await_suspend(handle);
}

template <typename T>
T ${cls::native_async_type}<T>::await_resume() const {
  return ${mem::sink}.await_resume();
}

inline ${cls::native_async_type}<void>::${cls::native_async_type}(${cls::result_sink_type}<void> sink) : ${mem::sink}(${namespace}::${fn::move}(sink)) {}

inline ${cls::result_sink_type}<void> ${cls::native_async_type}<void>::${fn::release}() {
  return ${namespace}::${fn::move}(${mem::sink});
}

inline ${typ::bool_type} ${cls::native_async_type}<void>::await_ready() const noexcept {
  return ${mem::sink}.await_ready();
}

inline ${typ::bool_type} ${cls::native_async_type}<void>::await_suspend(std::coroutine_handle<> handle) {
  return ${mem::sink}.await_suspend(handle);
}

inline void ${cls::native_async_type}<void>::await_resume() const {
  ${mem::sink}.await_resume();
}

template <typename T>
${cls::result_sink_type}<T> ${fn::native_async_to_result}(${cls::result_sink_type}<T> sink) {
  return ${namespace}::${fn::move}(sink);
}

template <typename T>
${cls::result_sink_type}<T> ${fn::native_async_to_result}(${cls::native_async_type}<T> async) {
  return async.${fn::release}();
}

template <typename T, typename Awaitable>
  requires(!std::is_same_v<std::remove_cvref_t<Awaitable>, ${cls::result_sink_type}<T>> && !std::is_same_v<std::remove_cvref_t<Awaitable>, ${cls::native_async_type}<T>>)
${cls::result_sink_type}<T> ${fn::native_async_to_result}(Awaitable&& awaitable) {
  auto parts = ${fn::make_result}<T>();
  complete_awaitable<T>(${namespace}::${fn::move}(parts.${mem::source}), ${namespace}::${fn::forward}<Awaitable>(awaitable));
  return ${namespace}::${fn::move}(parts.${mem::sink});
}

}  // namespace ${namespace}
