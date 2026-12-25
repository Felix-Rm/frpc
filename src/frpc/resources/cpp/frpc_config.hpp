#pragma once

#include <coroutine>
#include <cstddef>
#include <cstdint>
#include <functional>
#include <initializer_list>
#include <string>
#include <type_traits>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <variant>
#include <vector>

namespace ${namespace} {

// Codec types

using ${typ::bool_type} = bool;
using ${typ::char_type} = char;
using ${typ::u8_type} = std::uint8_t;
using ${typ::i8_type} = std::int8_t;
using ${typ::u16_type} = std::uint16_t;
using ${typ::i16_type} = std::int16_t;
using ${typ::u32_type} = std::uint32_t;
using ${typ::i32_type} = std::int32_t;
using ${typ::u64_type} = std::uint64_t;
using ${typ::i64_type} = std::int64_t;
using ${typ::f32_type} = float;
using ${typ::f64_type} = double;
using ${typ::size_type} = std::size_t;

using ${typ::string_type} = std::string;
using ${typ::bytes_type} = std::vector<${typ::u8_type}>;

template <typename T>
using ${typ::list_type} = std::vector<T>;

struct map_key_hash {
  template <typename K>
  ${typ::size_type} operator()(K const& key) const noexcept;
};

template <typename K, typename V>
using ${typ::map_type} = std::unordered_map<K, V, map_key_hash>;

template <typename T>
using ${typ::set_type} = std::unordered_set<T, map_key_hash>;

constexpr ${typ::size_type} ${fn::string_size}(${typ::string_type} const& self);
constexpr ${typ::char_type}* ${fn::string_data}(${typ::string_type}& self);
constexpr ${typ::char_type} const* ${fn::string_data}(${typ::string_type} const& self);
constexpr ${typ::bool_type} ${fn::string_reserve}(${typ::string_type}& self, ${typ::size_type} n);
constexpr ${typ::bool_type} ${fn::string_resize}(${typ::string_type}& self, ${typ::size_type} n);

constexpr ${typ::size_type} ${fn::bytes_size}(${typ::bytes_type} const& self);
constexpr ${typ::u8_type}* ${fn::bytes_data}(${typ::bytes_type}& self);
constexpr ${typ::u8_type} const* ${fn::bytes_data}(${typ::bytes_type} const& self);
constexpr ${typ::bool_type} ${fn::bytes_reserve}(${typ::bytes_type}& self, ${typ::size_type} n);
constexpr ${typ::bool_type} ${fn::bytes_resize}(${typ::bytes_type}& self, ${typ::size_type} n);

template <typename T>
constexpr ${typ::size_type} ${fn::list_size}(${typ::list_type}<T> const& self);
template <typename T>
constexpr auto ${fn::list_begin}(${typ::list_type}<T>& self);
template <typename T>
constexpr auto ${fn::list_begin}(${typ::list_type}<T> const& self);
template <typename T>
constexpr auto ${fn::list_end}(${typ::list_type}<T>& self);
template <typename T>
constexpr auto ${fn::list_end}(${typ::list_type}<T> const& self);
template <typename T>
constexpr void ${fn::list_push_back}(${typ::list_type}<T>& self, T value);
template <typename T>
constexpr ${typ::bool_type} ${fn::list_reserve}(${typ::list_type}<T>& self, ${typ::size_type} n);
template <typename T>
constexpr void ${fn::list_clear}(${typ::list_type}<T>& self);

template <typename It>
constexpr decltype(auto) ${fn::list_iterator_value}(It& self);
template <typename It>
constexpr It ${fn::list_iterator_next}(It self);
template <typename It>
constexpr ${typ::bool_type} ${fn::list_iterator_ne}(It const& self, It const& other);

template <typename K, typename V>
${typ::size_type} ${fn::map_size}(${typ::map_type}<K, V> const& self);
template <typename K, typename V>
auto ${fn::map_begin}(${typ::map_type}<K, V>& self);
template <typename K, typename V>
auto ${fn::map_begin}(${typ::map_type}<K, V> const& self);
template <typename K, typename V>
auto ${fn::map_end}(${typ::map_type}<K, V>& self);
template <typename K, typename V>
auto ${fn::map_end}(${typ::map_type}<K, V> const& self);
template <typename K, typename V>
void ${fn::map_insert}(${typ::map_type}<K, V>& self, K key, V value);
template <typename K, typename V>
void ${fn::map_clear}(${typ::map_type}<K, V>& self);

template <typename It>
decltype(auto) ${fn::map_iterator_key}(It& self);
template <typename It>
decltype(auto) ${fn::map_iterator_value}(It& self);
template <typename It>
It ${fn::map_iterator_next}(It self);
template <typename It>
${typ::bool_type} ${fn::map_iterator_ne}(It const& self, It const& other);

template <typename T>
${typ::size_type} ${fn::set_size}(${typ::set_type}<T> const& self);
template <typename T>
auto ${fn::set_begin}(${typ::set_type}<T>& self);
template <typename T>
auto ${fn::set_begin}(${typ::set_type}<T> const& self);
template <typename T>
auto ${fn::set_end}(${typ::set_type}<T>& self);
template <typename T>
auto ${fn::set_end}(${typ::set_type}<T> const& self);
template <typename T>
void ${fn::set_insert}(${typ::set_type}<T>& self, T value);
template <typename T>
${typ::bool_type} ${fn::set_reserve}(${typ::set_type}<T>& self, ${typ::size_type} n);
template <typename T>
void ${fn::set_clear}(${typ::set_type}<T>& self);

template <typename It>
decltype(auto) ${fn::set_iterator_value}(It& self);
template <typename It>
It ${fn::set_iterator_next}(It self);
template <typename It>
${typ::bool_type} ${fn::set_iterator_ne}(It const& self, It const& other);

template <typename... Vs>
using ${typ::alternative_type} = std::variant<Vs...>;

template <typename... Vs>
constexpr ${typ::size_type} ${fn::alternative_index}(${typ::alternative_type}<Vs...> const& self);
template <${typ::size_type} I, typename... Vs>
constexpr decltype(auto) ${fn::alternative_value}(${typ::alternative_type}<Vs...>& self);
template <${typ::size_type} I, typename... Vs>
constexpr decltype(auto) ${fn::alternative_value}(${typ::alternative_type}<Vs...> const& self);
template <typename Alt, typename V>
constexpr Alt ${fn::make_alternative}(${typ::size_type} index, V&& value);

// C++

template <typename Sig>
using ${typ::function_type} = std::function<Sig>;

template <typename Object, typename Class, typename R, typename... Args>
  requires(std::is_base_of_v<Class, Object>)
${typ::function_type}<R(Args...)> ${fn::make_function}(Object& object, R (Class::*target)(Args...));

template <typename T>
constexpr decltype(auto) ${fn::move}(T&& value) noexcept;

template <typename T>
constexpr T&& ${fn::forward}(std::remove_reference_t<T>& value) noexcept;

constexpr void ${fn::copy_bytes}(void* dest, void const* src, ${typ::size_type} n);

// Error

enum class ${cls::error_type} : ${typ::u8_type} {
  ${enm::ok} = 0,
  ${enm::no_pending_message_slot} = 1,
  ${enm::response_timeout} = 2,
  ${enm::msg_too_long} = 3,
  ${enm::invalid_enum} = 4,
  ${enm::invalid_variant} = 5,
  ${enm::invalid_call_id} = 6,
  ${enm::incomplete} = 7,
  ${enm::api_not_bound} = 8,
  ${enm::buffer_busy} = 9,
  ${enm::transport_error} = 10,
  ${enm::internal_error} = 11,
};

constexpr ${cls::error_type} ${fn::make_error_ok}();
constexpr ${cls::error_type} ${fn::make_error_no_pending_message_slot}();
constexpr ${cls::error_type} ${fn::make_error_response_timeout}();
constexpr ${cls::error_type} ${fn::make_error_msg_too_long}();
constexpr ${cls::error_type} ${fn::make_error_invalid_enum}();
constexpr ${cls::error_type} ${fn::make_error_invalid_variant}();
constexpr ${cls::error_type} ${fn::make_error_invalid_call_id}();
constexpr ${cls::error_type} ${fn::make_error_incomplete}();
constexpr ${cls::error_type} ${fn::make_error_api_not_bound}();
constexpr ${cls::error_type} ${fn::make_error_buffer_busy}();
constexpr ${cls::error_type} ${fn::make_error_transport_error}();
constexpr ${cls::error_type} ${fn::make_error_internal_error}();

// Timing

${typ::u32_type} ${fn::now_ms}();

// Buffer types

class ${cls::message_buffer_type} {
 public:
  class ${cls::view_type};
  class ${cls::const_view_type};

  class ${cls::view_type} {
   public:
    constexpr ${typ::size_type} size() const;
    constexpr ${typ::bool_type} empty() const;
    constexpr ${typ::u8_type}& operator[](${typ::size_type} i) const;
    constexpr ${typ::u8_type}* data() const;

    constexpr ${cls::view_type} subview(${typ::size_type} start) const;
    constexpr ${cls::view_type} subview(${typ::size_type} start, ${typ::size_type} count) const;

   private:
    friend class ${cls::message_buffer_type};
    friend class ${cls::const_view_type};
    constexpr ${cls::view_type}(${cls::message_buffer_type}& buffer, ${typ::size_type} offset, ${typ::size_type} size);

    ${cls::message_buffer_type}* ${mem::owner};
    ${typ::size_type} ${mem::offset};
    ${typ::size_type} ${mem::length};
  };

  class ${cls::const_view_type} {
   public:
    constexpr ${cls::const_view_type}(${cls::view_type} other);

    constexpr ${typ::size_type} size() const;
    constexpr ${typ::bool_type} empty() const;
    constexpr ${typ::u8_type} const& operator[](${typ::size_type} i) const;
    constexpr ${typ::u8_type} const* data() const;

    constexpr ${cls::const_view_type} subview(${typ::size_type} start) const;
    constexpr ${cls::const_view_type} subview(${typ::size_type} start, ${typ::size_type} count) const;

   private:
    friend class ${cls::message_buffer_type};
    constexpr ${cls::const_view_type}(${cls::message_buffer_type} const& buffer, ${typ::size_type} offset, ${typ::size_type} size);

    ${cls::message_buffer_type} const* ${mem::owner};
    ${typ::size_type} ${mem::offset};
    ${typ::size_type} ${mem::length};
  };

  ${cls::message_buffer_type}();
  explicit ${cls::message_buffer_type}(${typ::size_type} capacity);

  ${typ::size_type} size() const;
  ${typ::u8_type}* data();
  ${typ::u8_type} const* data() const;

  void clear();
  ${typ::bool_type} resize(${typ::size_type} n);
  ${typ::bool_type} reserve(${typ::size_type} n);

  ${cls::view_type} view(${typ::size_type} offset, ${typ::size_type} count);
  ${cls::const_view_type} const_view(${typ::size_type} offset, ${typ::size_type} count) const;

 private:
  std::vector<${typ::u8_type}> ${mem::storage}{};
};

template <typename T>
class ${cls::result_source_type};

class ${cls::result_source_handle} {
 public:
  ${cls::result_source_handle}() = default;
  template <typename T>
  ${cls::result_source_handle}(${cls::result_source_type}<T>&& source);
  ${cls::result_source_handle}(${cls::result_source_handle}&& other) noexcept;
  ${cls::result_source_handle}& operator=(${cls::result_source_handle}&& other) noexcept;
  ${cls::result_source_handle}(${cls::result_source_handle} const&) = delete;
  ${cls::result_source_handle}& operator=(${cls::result_source_handle} const&) = delete;
  ~${cls::result_source_handle}();

  template <typename T>
  void ${fn::set_value}(T const& value);

  void ${fn::set_value}();

  void ${fn::set_error}(${cls::error_type} err);

 private:
  void ${fn::reset}();

  alignas(void*) ${typ::u8_type} ${mem::storage}[sizeof(void*)]{};
  void (*${mem::destroy_fn})(void*) = nullptr;
  void (*${mem::move_fn})(void*, void*) = nullptr;
  void (*${mem::set_error_fn})(void*, ${cls::error_type}) = nullptr;
};

class ${cls::active_call_buffer_type} {
 public:
  struct ${cls::element_type} {
    ${typ::u16_type} ${mem::correlation}{};
    ${cls::result_source_handle} ${mem::source}{};
    ${typ::u32_type} ${mem::timeout_ms}{};
    ${typ::u32_type} ${mem::started_ms}{};
  };

  class ${typ::iterator_type} {
   public:
    ${typ::iterator_type}() = default;
    explicit ${typ::iterator_type}(${cls::element_type}* ptr);
    ${cls::element_type}& value() const;
    ${typ::iterator_type} operator++();
    ${typ::bool_type} operator!=(${typ::iterator_type} other) const;

   private:
    ${cls::element_type}* ${mem::ptr} = nullptr;
  };

  ${typ::size_type} size() const;
  ${typ::bool_type} insert(${cls::element_type} element);
  ${typ::iterator_type} begin();
  ${typ::iterator_type} end();

 private:
  std::vector<${cls::element_type}> ${mem::slots}{};
};

// Result types

template <typename T>
class ${cls::result_sink_type};

template <typename T>
class ${cls::native_async_type};

template <typename T>
class ${cls::result_source_type};

template <typename T>
struct ${cls::result_parts};

template <typename T>
class ${cls::result_source_type} {
 public:
  ${cls::result_source_type}() = default;
  ${cls::result_source_type}(${cls::result_source_type}&& other) noexcept;
  ${cls::result_source_type}& operator=(${cls::result_source_type}&& other) noexcept;
  ${cls::result_source_type}(${cls::result_source_type} const&) = delete;
  ${cls::result_source_type}& operator=(${cls::result_source_type} const&) = delete;
  ~${cls::result_source_type}();

  void ${fn::set_value}(T const& value);
  void ${fn::set_error}(${cls::error_type} err);

 private:
  friend class ${cls::result_sink_type}<T>;
  template <typename U>
  friend ${cls::result_parts}<U> ${fn::make_result}();

  void ${fn::relink}();

  ${cls::result_sink_type}<T>* ${mem::sink} = nullptr;
};

template <>
class ${cls::result_source_type}<void> {
 public:
  ${cls::result_source_type}() = default;
  ${cls::result_source_type}(${cls::result_source_type}&& other) noexcept;
  ${cls::result_source_type}& operator=(${cls::result_source_type}&& other) noexcept;
  ${cls::result_source_type}(${cls::result_source_type} const&) = delete;
  ${cls::result_source_type}& operator=(${cls::result_source_type} const&) = delete;
  ~${cls::result_source_type}();

  void ${fn::set_value}();
  void ${fn::set_error}(${cls::error_type} err);

 private:
  friend class ${cls::result_sink_type}<void>;
  template <typename U>
  friend ${cls::result_parts}<U> ${fn::make_result}();

  void ${fn::relink}();

  ${cls::result_sink_type}<void>* ${mem::sink} = nullptr;
};

template <typename T>
class ${cls::result_sink_type} {
 public:
  using ${typ::result_fn_type} = ${typ::function_type}<void(T const&)>;
  using ${typ::error_fn_type} = ${typ::function_type}<void(${cls::error_type})>;

  ${cls::result_sink_type}(${cls::result_sink_type}&& other) noexcept;
  ${cls::result_sink_type}& operator=(${cls::result_sink_type}&& other) noexcept;
  ${cls::result_sink_type}(${cls::result_sink_type} const&) = delete;
  ${cls::result_sink_type}& operator=(${cls::result_sink_type} const&) = delete;
  ~${cls::result_sink_type}();

  ${cls::result_sink_type}();

  void ${fn::on_result}(${typ::result_fn_type} fn);
  void ${fn::on_error}(${typ::error_fn_type} fn);

 private:
  friend class ${cls::result_source_type}<T>;
  friend class ${cls::native_async_type}<T>;
  template <typename U>
  friend ${cls::result_parts}<U> ${fn::make_result}();

  ${typ::bool_type} await_ready() const noexcept;
  ${typ::bool_type} await_suspend(std::coroutine_handle<> handle);
  T await_resume() const;

  void ${fn::relink}();
  void ${fn::set_value}(T const& value);
  void ${fn::set_error}(${cls::error_type} err);
  void ${fn::resume_awaiter}();

  struct ${cls::result_empty} {};

  ${cls::result_source_type}<T>* ${mem::source} = nullptr;
  ${typ::result_fn_type} ${mem::result_fn};
  ${typ::error_fn_type} ${mem::error_fn};
  ${typ::alternative_type}<${cls::result_empty}, T, ${cls::error_type}> ${mem::state}{};
  std::coroutine_handle<> ${mem::awaiter}{};
};

template <>
class ${cls::result_sink_type}<void> {
 public:
  using ${typ::result_fn_type} = ${typ::function_type}<void()>;
  using ${typ::error_fn_type} = ${typ::function_type}<void(${cls::error_type})>;

  ${cls::result_sink_type}(${cls::result_sink_type}&& other) noexcept;
  ${cls::result_sink_type}& operator=(${cls::result_sink_type}&& other) noexcept;
  ${cls::result_sink_type}(${cls::result_sink_type} const&) = delete;
  ${cls::result_sink_type}& operator=(${cls::result_sink_type} const&) = delete;
  ~${cls::result_sink_type}();

  ${cls::result_sink_type}();

  void ${fn::on_result}(${typ::result_fn_type} fn);
  void ${fn::on_error}(${typ::error_fn_type} fn);

 private:
  friend class ${cls::result_source_type}<void>;
  friend class ${cls::native_async_type}<void>;
  template <typename U>
  friend ${cls::result_parts}<U> ${fn::make_result}();

  ${typ::bool_type} await_ready() const noexcept;
  ${typ::bool_type} await_suspend(std::coroutine_handle<> handle);
  void await_resume() const;

  void ${fn::relink}();
  void ${fn::set_value}();
  void ${fn::set_error}(${cls::error_type} err);
  void ${fn::resume_awaiter}();

  struct ${cls::result_empty} {};
  struct ${cls::result_ok} {};

  ${cls::result_source_type}<void>* ${mem::source} = nullptr;
  ${typ::result_fn_type} ${mem::result_fn};
  ${typ::error_fn_type} ${mem::error_fn};
  ${typ::alternative_type}<${cls::result_empty}, ${cls::result_ok}, ${cls::error_type}> ${mem::state}{};
  std::coroutine_handle<> ${mem::awaiter}{};
};

template <typename T>
struct ${cls::result_parts} {
  ${cls::result_sink_type}<T> ${mem::sink};
  ${cls::result_source_type}<T> ${mem::source};
};

template <typename T>
${cls::result_parts}<T> ${fn::make_result}();

template <typename T>
class ${cls::native_async_type} {
 public:
  explicit ${cls::native_async_type}(${cls::result_sink_type}<T> sink);
  ${cls::native_async_type}(${cls::native_async_type}&&) noexcept = default;
  ${cls::native_async_type}& operator=(${cls::native_async_type}&&) noexcept = default;
  ${cls::native_async_type}(${cls::native_async_type} const&) = delete;
  ${cls::native_async_type}& operator=(${cls::native_async_type} const&) = delete;

  ${cls::result_sink_type}<T> ${fn::release}();

  ${typ::bool_type} await_ready() const noexcept;
  ${typ::bool_type} await_suspend(std::coroutine_handle<> handle);
  T await_resume() const;

 private:
  ${cls::result_sink_type}<T> ${mem::sink};
};

template <>
class ${cls::native_async_type}<void> {
 public:
  explicit ${cls::native_async_type}(${cls::result_sink_type}<void> sink);
  ${cls::native_async_type}(${cls::native_async_type}&&) noexcept = default;
  ${cls::native_async_type}& operator=(${cls::native_async_type}&&) noexcept = default;
  ${cls::native_async_type}(${cls::native_async_type} const&) = delete;
  ${cls::native_async_type}& operator=(${cls::native_async_type} const&) = delete;

  ${cls::result_sink_type}<void> ${fn::release}();

  ${typ::bool_type} await_ready() const noexcept;
  ${typ::bool_type} await_suspend(std::coroutine_handle<> handle);
  void await_resume() const;

 private:
  ${cls::result_sink_type}<void> ${mem::sink};
};

template <typename T>
auto ${fn::result_to_native_async}(${cls::result_sink_type}<T> sink) {
  return ${cls::native_async_type}<T>(${namespace}::${fn::move}(sink));
}

template <typename T>
${cls::result_sink_type}<T> ${fn::native_async_to_result}(${cls::result_sink_type}<T> sink);

template <typename T>
${cls::result_sink_type}<T> ${fn::native_async_to_result}(${cls::native_async_type}<T> async);

template <typename T, typename Awaitable>
  requires(!std::is_same_v<std::remove_cvref_t<Awaitable>, ${cls::result_sink_type}<T>> && !std::is_same_v<std::remove_cvref_t<Awaitable>, ${cls::native_async_type}<T>>)
${cls::result_sink_type}<T> ${fn::native_async_to_result}(Awaitable&& awaitable);

}  // namespace ${namespace}

#include "frpc_config.ipp"
