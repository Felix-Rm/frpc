#pragma once

#include <coroutine>
#include <cstddef>
#include <cstdint>
#include <functional>
#include <initializer_list>
#include <string>
#include <type_traits>
#include <unordered_map>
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

class ${typ::string_type} {
 public:
  constexpr ${typ::string_type}() = default;
  constexpr ${typ::string_type}(${typ::char_type} const* text);
  constexpr ${typ::string_type}(${typ::string_type} const&) = default;
  constexpr ${typ::string_type}(${typ::string_type}&&) = default;
  constexpr ${typ::string_type}& operator=(${typ::string_type} const&) = default;
  constexpr ${typ::string_type}& operator=(${typ::string_type}&&) = default;

  constexpr ${typ::size_type} size() const;
  constexpr ${typ::char_type}* data();
  constexpr ${typ::char_type} const* data() const;
  constexpr ${typ::bool_type} reserve(${typ::size_type} n);
  constexpr ${typ::bool_type} resize(${typ::size_type} n);

  constexpr ${typ::bool_type} operator==(${typ::string_type} const& other) const;
  constexpr ${typ::bool_type} operator==(${typ::char_type} const* other) const;

 private:
  std::string ${mem::storage}{};
};

class ${typ::bytes_type} {
 public:
  constexpr ${typ::bytes_type}() = default;
  constexpr ${typ::bytes_type}(std::initializer_list<${typ::u8_type}> values);
  constexpr ${typ::bytes_type}(${typ::bytes_type} const&) = default;
  constexpr ${typ::bytes_type}(${typ::bytes_type}&&) = default;
  constexpr ${typ::bytes_type}& operator=(${typ::bytes_type} const&) = default;
  constexpr ${typ::bytes_type}& operator=(${typ::bytes_type}&&) = default;

  constexpr ${typ::size_type} size() const;
  constexpr ${typ::u8_type}* data();
  constexpr ${typ::u8_type} const* data() const;
  constexpr ${typ::bool_type} reserve(${typ::size_type} n);
  constexpr ${typ::bool_type} resize(${typ::size_type} n);

  constexpr ${typ::bool_type} operator==(${typ::bytes_type} const& other) const;

 private:
  std::vector<${typ::u8_type}> ${mem::storage}{};
};

template <typename T>
class ${typ::list_type} {
 public:
  class ${typ::iterator_type} {
   public:
    constexpr ${typ::iterator_type}() = default;
    constexpr explicit ${typ::iterator_type}(T* ptr);
    constexpr T& value() const;
    constexpr ${typ::iterator_type} operator++();
    constexpr ${typ::bool_type} operator!=(${typ::iterator_type} other) const;

   private:
    T* ${mem::ptr} = nullptr;
  };

  class ${cls::const_iterator_type} {
   public:
    constexpr ${cls::const_iterator_type}() = default;
    constexpr explicit ${cls::const_iterator_type}(T const* ptr);
    constexpr T const& value() const;
    constexpr ${cls::const_iterator_type} operator++();
    constexpr ${typ::bool_type} operator!=(${cls::const_iterator_type} other) const;

   private:
    T const* ${mem::ptr} = nullptr;
  };

  constexpr ${typ::list_type}() = default;
  constexpr ${typ::list_type}(std::initializer_list<T> values);
  constexpr ${typ::list_type}(${typ::list_type} const&) = default;
  constexpr ${typ::list_type}(${typ::list_type}&&) = default;
  constexpr ${typ::list_type}& operator=(${typ::list_type} const&) = default;
  constexpr ${typ::list_type}& operator=(${typ::list_type}&&) = default;

  constexpr ${typ::size_type} size() const;
  constexpr ${typ::iterator_type} begin();
  constexpr ${typ::iterator_type} end();
  constexpr ${cls::const_iterator_type} begin() const;
  constexpr ${cls::const_iterator_type} end() const;
  constexpr void push_back(T value);
  constexpr ${typ::bool_type} reserve(${typ::size_type} n);
  constexpr void clear();

 private:
  std::vector<T> ${mem::storage}{};
};

template <typename K, typename V>
class ${typ::map_type} {
 public:
  class ${typ::iterator_type} {
   public:
    using ${cls::storage_iterator} = typename std::unordered_map<K, V>::iterator;
    ${typ::iterator_type}() = default;
    explicit ${typ::iterator_type}(${cls::storage_iterator} it);
    K const& key() const;
    V& value() const;
    ${typ::iterator_type} operator++();
    ${typ::bool_type} operator!=(${typ::iterator_type} other) const;

   private:
    ${cls::storage_iterator} ${mem::it}{};
  };

  class ${cls::const_iterator_type} {
   public:
    using ${cls::storage_iterator} = typename std::unordered_map<K, V>::const_iterator;
    ${cls::const_iterator_type}() = default;
    explicit ${cls::const_iterator_type}(${cls::storage_iterator} it);
    K const& key() const;
    V const& value() const;
    ${cls::const_iterator_type} operator++();
    ${typ::bool_type} operator!=(${cls::const_iterator_type} other) const;

   private:
    ${cls::storage_iterator} ${mem::it}{};
  };

  ${typ::map_type}() = default;
  ${typ::map_type}(std::initializer_list<std::pair<K, V>> values);
  ${typ::map_type}(${typ::map_type} const&) = default;
  ${typ::map_type}(${typ::map_type}&&) = default;
  ${typ::map_type}& operator=(${typ::map_type} const&) = default;
  ${typ::map_type}& operator=(${typ::map_type}&&) = default;

  ${typ::size_type} size() const;
  ${typ::iterator_type} begin();
  ${typ::iterator_type} end();
  ${cls::const_iterator_type} begin() const;
  ${cls::const_iterator_type} end() const;
  void insert(K key, V value);
  void clear();

 private:
  std::unordered_map<K, V> ${mem::storage}{};
};

template <typename... Vs>
class ${typ::alternative_type} {
 public:
  constexpr ${typ::alternative_type}() = default;
  template <typename V>
    requires(!std::is_same_v<std::remove_cvref_t<V>, ${typ::alternative_type}>)
  constexpr ${typ::alternative_type}(V&& value);
  constexpr ${typ::alternative_type}(${typ::alternative_type} const&) = default;
  constexpr ${typ::alternative_type}(${typ::alternative_type}&&) = default;
  constexpr ${typ::alternative_type}& operator=(${typ::alternative_type} const&) = default;
  constexpr ${typ::alternative_type}& operator=(${typ::alternative_type}&&) = default;
  template <typename V>
    requires(!std::is_same_v<std::remove_cvref_t<V>, ${typ::alternative_type}>)
  constexpr ${typ::alternative_type}& operator=(V&& value);

  constexpr ${typ::size_type} index() const;
  template <${typ::size_type} I>
  constexpr decltype(auto) value();
  template <${typ::size_type} I>
  constexpr decltype(auto) value() const;

 private:
  std::variant<Vs...> ${mem::storage}{};
};

// C++

template <typename Sig>
class ${typ::function_type};

template <typename R, typename... Args>
class ${typ::function_type}<R(Args...)> {
 public:
  ${typ::function_type}() = default;
  ${typ::function_type}(${typ::function_type} const&) = default;
  ${typ::function_type}(${typ::function_type}&&) = default;
  ${typ::function_type}& operator=(${typ::function_type} const&) = default;
  ${typ::function_type}& operator=(${typ::function_type}&&) = default;

  ${typ::function_type}(R (*callback)(Args...));
  template <typename Object, typename Class>
    requires(std::is_base_of_v<Class, Object>)
  ${typ::function_type}(Object* object, R (Class::*target)(Args...));

  explicit operator ${typ::bool_type}() const;
  R operator()(Args... args) const;

 private:
  template <${typ::size_type} I>
  static auto ${fn::placeholder}();
  template <typename C, typename M, ${typ::size_type}... I>
  static std::function<R(Args...)> ${fn::bind_member}(C* object, M target, std::index_sequence<I...>);

  std::function<R(Args...)> ${mem::storage};
};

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

  ${typ::bool_type} await_ready() const noexcept;
  ${typ::bool_type} await_suspend(std::coroutine_handle<> handle);
  T await_resume() const;

 private:
  friend class ${cls::result_source_type}<T>;
  template <typename U>
  friend ${cls::result_parts}<U> ${fn::make_result}();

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

  ${typ::bool_type} await_ready() const noexcept;
  ${typ::bool_type} await_suspend(std::coroutine_handle<> handle);
  void await_resume() const;

 private:
  friend class ${cls::result_source_type}<void>;
  template <typename U>
  friend ${cls::result_parts}<U> ${fn::make_result}();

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

}  // namespace ${namespace}

namespace std {

template <>
struct hash<${namespace}::${typ::string_type}> {
  constexpr ${namespace}::${typ::size_type} operator()(${namespace}::${typ::string_type} const& key) const noexcept;
};

template <>
struct hash<${namespace}::${typ::bytes_type}> {
  constexpr ${namespace}::${typ::size_type} operator()(${namespace}::${typ::bytes_type} const& key) const noexcept;
};

}  // namespace std

#include "frpc_config.ipp"
