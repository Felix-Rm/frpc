#pragma once

#include <chrono>
#include <cstring>
#include <new>

namespace ${namespace} {

// Codec types

constexpr ${typ::string_type}::${typ::string_type}(${typ::char_type} const* text) {
  ${typ::size_type} n = 0;
  while (text[n] != 0) ++n;
  ${mem::storage}.assign(text, n);
}

constexpr ${typ::size_type} ${typ::string_type}::size() const { return ${mem::storage}.size(); }

constexpr ${typ::char_type}* ${typ::string_type}::data() { return ${mem::storage}.data(); }

constexpr ${typ::char_type} const* ${typ::string_type}::data() const { return ${mem::storage}.data(); }

constexpr ${typ::bool_type} ${typ::string_type}::reserve(${typ::size_type} n) {
  try {
    ${mem::storage}.reserve(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

constexpr ${typ::bool_type} ${typ::string_type}::resize(${typ::size_type} n) {
  try {
    ${mem::storage}.resize(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

constexpr ${typ::bool_type} ${typ::string_type}::operator==(${typ::string_type} const& other) const {
  if (size() != other.size()) return false;
  for (${typ::size_type} i = 0; i < size(); ++i) {
    if (data()[i] != other.data()[i]) return false;
  }
  return true;
}

constexpr ${typ::bool_type} ${typ::string_type}::operator==(${typ::char_type} const* other) const {
  ${typ::size_type} n = 0;
  while (other[n] != 0) ++n;
  if (size() != n) return false;
  for (${typ::size_type} i = 0; i < n; ++i) {
    if (data()[i] != other[i]) return false;
  }
  return true;
}

constexpr ${typ::bytes_type}::${typ::bytes_type}(std::initializer_list<${typ::u8_type}> values) : ${mem::storage}(values) {}

constexpr ${typ::size_type} ${typ::bytes_type}::size() const { return ${mem::storage}.size(); }

constexpr ${typ::u8_type}* ${typ::bytes_type}::data() { return ${mem::storage}.data(); }

constexpr ${typ::u8_type} const* ${typ::bytes_type}::data() const { return ${mem::storage}.data(); }

constexpr ${typ::bool_type} ${typ::bytes_type}::reserve(${typ::size_type} n) {
  try {
    ${mem::storage}.reserve(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

constexpr ${typ::bool_type} ${typ::bytes_type}::resize(${typ::size_type} n) {
  try {
    ${mem::storage}.resize(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

constexpr ${typ::bool_type} ${typ::bytes_type}::operator==(${typ::bytes_type} const& other) const {
  if (size() != other.size()) return false;
  for (${typ::size_type} i = 0; i < size(); ++i) {
    if (data()[i] != other.data()[i]) return false;
  }
  return true;
}

template <typename T>
constexpr ${typ::list_type}<T>::${typ::iterator_type}::${typ::iterator_type}(T* ptr) : ${mem::ptr}(ptr) {}

template <typename T>
constexpr T& ${typ::list_type}<T>::${typ::iterator_type}::value() const {
  return *${mem::ptr};
}

template <typename T>
constexpr ${typ::list_type}<T>::${typ::iterator_type} ${typ::list_type}<T>::${typ::iterator_type}::operator++() {
  ++${mem::ptr};
  return *this;
}

template <typename T>
constexpr ${typ::bool_type} ${typ::list_type}<T>::${typ::iterator_type}::operator!=(${typ::iterator_type} other) const {
  return ${mem::ptr} != other.${mem::ptr};
}

template <typename T>
constexpr ${typ::list_type}<T>::${cls::const_iterator_type}::${cls::const_iterator_type}(T const* ptr) : ${mem::ptr}(ptr) {}

template <typename T>
constexpr T const& ${typ::list_type}<T>::${cls::const_iterator_type}::value() const {
  return *${mem::ptr};
}

template <typename T>
constexpr ${typ::list_type}<T>::${cls::const_iterator_type} ${typ::list_type}<T>::${cls::const_iterator_type}::operator++() {
  ++${mem::ptr};
  return *this;
}

template <typename T>
constexpr ${typ::bool_type} ${typ::list_type}<T>::${cls::const_iterator_type}::operator!=(${cls::const_iterator_type} other) const {
  return ${mem::ptr} != other.${mem::ptr};
}

template <typename T>
constexpr ${typ::list_type}<T>::${typ::list_type}(std::initializer_list<T> values) : ${mem::storage}(values) {}

template <typename T>
constexpr ${typ::size_type} ${typ::list_type}<T>::size() const {
  return ${mem::storage}.size();
}

template <typename T>
constexpr ${typ::list_type}<T>::${typ::iterator_type} ${typ::list_type}<T>::begin() {
  return ${typ::iterator_type}{${mem::storage}.data()};
}

template <typename T>
constexpr ${typ::list_type}<T>::${typ::iterator_type} ${typ::list_type}<T>::end() {
  return ${typ::iterator_type}{${mem::storage}.data() + ${mem::storage}.size()};
}

template <typename T>
constexpr ${typ::list_type}<T>::${cls::const_iterator_type} ${typ::list_type}<T>::begin() const {
  return ${cls::const_iterator_type}{${mem::storage}.data()};
}

template <typename T>
constexpr ${typ::list_type}<T>::${cls::const_iterator_type} ${typ::list_type}<T>::end() const {
  return ${cls::const_iterator_type}{${mem::storage}.data() + ${mem::storage}.size()};
}

template <typename T>
constexpr void ${typ::list_type}<T>::push_back(T value) {
  ${mem::storage}.push_back(${fn::move}(value));
}

template <typename T>
constexpr ${typ::bool_type} ${typ::list_type}<T>::reserve(${typ::size_type} n) {
  try {
    ${mem::storage}.reserve(n);
  } catch (std::bad_alloc const&) {
    return false;
  }
  return true;
}

template <typename T>
constexpr void ${typ::list_type}<T>::clear() {
  ${mem::storage}.clear();
}

template <typename K, typename V>
${typ::map_type}<K, V>::${typ::iterator_type}::${typ::iterator_type}(${cls::storage_iterator} it) : ${mem::it}(it) {}

template <typename K, typename V>
K const& ${typ::map_type}<K, V>::${typ::iterator_type}::key() const {
  return ${mem::it}->first;
}

template <typename K, typename V>
V& ${typ::map_type}<K, V>::${typ::iterator_type}::value() const {
  return ${mem::it}->second;
}

template <typename K, typename V>
${typ::map_type}<K, V>::${typ::iterator_type} ${typ::map_type}<K, V>::${typ::iterator_type}::operator++() {
  ++${mem::it};
  return *this;
}

template <typename K, typename V>
${typ::bool_type} ${typ::map_type}<K, V>::${typ::iterator_type}::operator!=(${typ::iterator_type} other) const {
  return ${mem::it} != other.${mem::it};
}

template <typename K, typename V>
${typ::map_type}<K, V>::${cls::const_iterator_type}::${cls::const_iterator_type}(${cls::storage_iterator} it) : ${mem::it}(it) {}

template <typename K, typename V>
K const& ${typ::map_type}<K, V>::${cls::const_iterator_type}::key() const {
  return ${mem::it}->first;
}

template <typename K, typename V>
V const& ${typ::map_type}<K, V>::${cls::const_iterator_type}::value() const {
  return ${mem::it}->second;
}

template <typename K, typename V>
${typ::map_type}<K, V>::${cls::const_iterator_type} ${typ::map_type}<K, V>::${cls::const_iterator_type}::operator++() {
  ++${mem::it};
  return *this;
}

template <typename K, typename V>
${typ::bool_type} ${typ::map_type}<K, V>::${cls::const_iterator_type}::operator!=(${cls::const_iterator_type} other) const {
  return ${mem::it} != other.${mem::it};
}

template <typename K, typename V>
${typ::map_type}<K, V>::${typ::map_type}(std::initializer_list<std::pair<K, V>> values) {
  for (auto const& entry : values) ${mem::storage}.insert(entry);
}

template <typename K, typename V>
${typ::size_type} ${typ::map_type}<K, V>::size() const {
  return ${mem::storage}.size();
}

template <typename K, typename V>
${typ::map_type}<K, V>::${typ::iterator_type} ${typ::map_type}<K, V>::begin() {
  return ${typ::iterator_type}{${mem::storage}.begin()};
}

template <typename K, typename V>
${typ::map_type}<K, V>::${typ::iterator_type} ${typ::map_type}<K, V>::end() {
  return ${typ::iterator_type}{${mem::storage}.end()};
}

template <typename K, typename V>
${typ::map_type}<K, V>::${cls::const_iterator_type} ${typ::map_type}<K, V>::begin() const {
  return ${cls::const_iterator_type}{${mem::storage}.begin()};
}

template <typename K, typename V>
${typ::map_type}<K, V>::${cls::const_iterator_type} ${typ::map_type}<K, V>::end() const {
  return ${cls::const_iterator_type}{${mem::storage}.end()};
}

template <typename K, typename V>
void ${typ::map_type}<K, V>::insert(K key, V value) {
  ${mem::storage}.insert({${fn::move}(key), ${fn::move}(value)});
}

template <typename K, typename V>
void ${typ::map_type}<K, V>::clear() {
  ${mem::storage}.clear();
}

template <typename... Vs>
template <typename V>
  requires(!std::is_same_v<std::remove_cvref_t<V>, ${typ::alternative_type}<Vs...>>)
constexpr ${typ::alternative_type}<Vs...>::${typ::alternative_type}(V&& value) : ${mem::storage}(${fn::forward}<V>(value)) {}

template <typename... Vs>
template <typename V>
  requires(!std::is_same_v<std::remove_cvref_t<V>, ${typ::alternative_type}<Vs...>>)
constexpr ${typ::alternative_type}<Vs...>& ${typ::alternative_type}<Vs...>::operator=(V&& value) {
  ${mem::storage} = ${fn::forward}<V>(value);
  return *this;
}

template <typename... Vs>
constexpr ${typ::size_type} ${typ::alternative_type}<Vs...>::index() const {
  return ${mem::storage}.index();
}

template <typename... Vs>
template <${typ::size_type} I>
constexpr decltype(auto) ${typ::alternative_type}<Vs...>::value() {
  return std::get<I>(${mem::storage});
}

template <typename... Vs>
template <${typ::size_type} I>
constexpr decltype(auto) ${typ::alternative_type}<Vs...>::value() const {
  return std::get<I>(${mem::storage});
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

template <typename R, typename... Args>
${typ::function_type}<R(Args...)>::${typ::function_type}(R (*callback)(Args...)) : ${mem::storage}(callback) {}

template <typename R, typename... Args>
template <typename Object, typename Class>
  requires(std::is_base_of_v<Class, Object>)
${typ::function_type}<R(Args...)>::${typ::function_type}(Object* object, R (Class::*target)(Args...)) : ${mem::storage}(${fn::bind_member}(object, target, std::index_sequence_for<Args...>{})) {}

template <typename R, typename... Args>
${typ::function_type}<R(Args...)>::operator ${typ::bool_type}() const {
  return static_cast<${typ::bool_type}>(${mem::storage});
}

template <typename R, typename... Args>
R ${typ::function_type}<R(Args...)>::operator()(Args... args) const {
  return ${mem::storage}(${fn::forward}<Args>(args)...);
}

template <typename R, typename... Args>
template <${typ::size_type} I>
auto ${typ::function_type}<R(Args...)>::${fn::placeholder}() {
  if constexpr (I == 0) return std::placeholders::_1;
  else if constexpr (I == 1) return std::placeholders::_2;
  else if constexpr (I == 2) return std::placeholders::_3;
  else if constexpr (I == 3) return std::placeholders::_4;
  else if constexpr (I == 4) return std::placeholders::_5;
  else if constexpr (I == 5) return std::placeholders::_6;
  else if constexpr (I == 6) return std::placeholders::_7;
  else if constexpr (I == 7) return std::placeholders::_8;
  else static_assert(I < 8);
}

template <typename R, typename... Args>
template <typename C, typename M, ${typ::size_type}... I>
std::function<R(Args...)> ${typ::function_type}<R(Args...)>::${fn::bind_member}(C* object, M target, std::index_sequence<I...>) {
  return std::bind(target, object, ${fn::placeholder}<I>()...);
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
  new (${mem::storage}) ${cls::result_source_type}<T>(${fn::move}(source));
  ${mem::destroy_fn} = [](void* ptr) { static_cast<${cls::result_source_type}<T>*>(ptr)->~${cls::result_source_type}<T>(); };
  ${mem::move_fn} = [](void* dst, void* src) {
    new (dst) ${cls::result_source_type}<T>(${fn::move}(*static_cast<${cls::result_source_type}<T>*>(src)));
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
      ${mem::state}(${fn::move}(other.${mem::state})),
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
  ${mem::state} = ${fn::move}(other.${mem::state});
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
  if (${mem::state}.index() == 1) {
    if (${mem::result_fn}) ${mem::result_fn}(${mem::state}.template value<1>());
  }
}

template <typename T>
void ${cls::result_sink_type}<T>::${fn::on_error}(${typ::error_fn_type} fn) {
  ${mem::error_fn} = std::move(fn);
  if (${mem::state}.index() == 2) {
    if (${mem::error_fn}) ${mem::error_fn}(${mem::state}.template value<2>());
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
  return ${mem::state}.index() != 0;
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
  if (${mem::state}.index() == 2) throw ${mem::state}.template value<2>();
  return ${mem::state}.template value<1>();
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
      ${mem::state}(${fn::move}(other.${mem::state})),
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
  ${mem::state} = ${fn::move}(other.${mem::state});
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
  if (${mem::state}.index() == 1) {
    if (${mem::result_fn}) ${mem::result_fn}();
  }
}

inline void ${cls::result_sink_type}<void>::${fn::on_error}(${typ::error_fn_type} fn) {
  ${mem::error_fn} = std::move(fn);
  if (${mem::state}.index() == 2) {
    if (${mem::error_fn}) ${mem::error_fn}(${mem::state}.template value<2>());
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
  return ${mem::state}.index() != 0;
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
  if (${mem::state}.index() == 2) throw ${mem::state}.template value<2>();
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
      ${mem::slots}[i] = ${fn::move}(element);
      return true;
    }
  }
  try {
    ${mem::slots}.reserve(${mem::slots}.size() + 1);
  } catch (std::bad_alloc const&) {
    element.${mem::source}.${fn::set_error}(${fn::make_error_no_pending_message_slot}());
    return false;
  }
  ${mem::slots}.push_back(${fn::move}(element));
  return true;
}

inline ${cls::active_call_buffer_type}::${typ::iterator_type} ${cls::active_call_buffer_type}::begin() {
  return ${typ::iterator_type}{${mem::slots}.data()};
}

inline ${cls::active_call_buffer_type}::${typ::iterator_type} ${cls::active_call_buffer_type}::end() {
  return ${typ::iterator_type}{${mem::slots}.data() + ${mem::slots}.size()};
}

}  // namespace ${namespace}

constexpr ${namespace}::${typ::size_type} std::hash<${namespace}::${typ::string_type}>::operator()(${namespace}::${typ::string_type} const& key) const noexcept {
  ${namespace}::${typ::size_type} hash = 1469598103934665603ull;
  for (${namespace}::${typ::size_type} i = 0; i < key.size(); ++i) {
    hash ^= static_cast<${namespace}::${typ::u8_type}>(key.data()[i]);
    hash *= 1099511628211ull;
  }
  return hash;
}

constexpr ${namespace}::${typ::size_type} std::hash<${namespace}::${typ::bytes_type}>::operator()(${namespace}::${typ::bytes_type} const& key) const noexcept {
  ${namespace}::${typ::size_type} hash = 1469598103934665603ull;
  for (${namespace}::${typ::size_type} i = 0; i < key.size(); ++i) {
    hash ^= key.data()[i];
    hash *= 1099511628211ull;
  }
  return hash;
}
