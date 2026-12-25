#pragma once

#include "client_inbound_api.hpp"

#include <coroutine>
#include <exception>
#include <utility>

template <typename T>
struct client_task {
  struct promise_type {
    T value{};
    std::exception_ptr error{};

    client_task get_return_object() { return client_task{std::coroutine_handle<promise_type>::from_promise(*this)}; }
    std::suspend_never initial_suspend() noexcept { return {}; }
    std::suspend_always final_suspend() noexcept { return {}; }
    void return_value(T next) { value = client::config::move(next); }
    void unhandled_exception() { error = std::current_exception(); }
  };

  std::coroutine_handle<promise_type> handle{};

  client_task() = default;
  explicit client_task(std::coroutine_handle<promise_type> handle) : handle(handle) {}
  client_task(client_task&& other) noexcept : handle(std::exchange(other.handle, {})) {}
  client_task(client_task const&) = delete;
  client_task& operator=(client_task&&) = delete;
  client_task& operator=(client_task const&) = delete;
  ~client_task() {
    if (handle) handle.destroy();
  }

  bool await_ready() const noexcept { return handle.done(); }
  void await_suspend(std::coroutine_handle<>) const noexcept {}
  T await_resume() {
    if (handle.promise().error) std::rethrow_exception(handle.promise().error);
    return client::config::move(handle.promise().value);
  }
};

template <>
struct client_task<void> {
  struct promise_type {
    std::exception_ptr error{};

    client_task get_return_object() { return client_task{std::coroutine_handle<promise_type>::from_promise(*this)}; }
    std::suspend_never initial_suspend() noexcept { return {}; }
    std::suspend_always final_suspend() noexcept { return {}; }
    void return_void() {}
    void unhandled_exception() { error = std::current_exception(); }
  };

  std::coroutine_handle<promise_type> handle{};

  client_task() = default;
  explicit client_task(std::coroutine_handle<promise_type> handle) : handle(handle) {}
  client_task(client_task&& other) noexcept : handle(std::exchange(other.handle, {})) {}
  client_task(client_task const&) = delete;
  client_task& operator=(client_task&&) = delete;
  client_task& operator=(client_task const&) = delete;
  ~client_task() {
    if (handle) handle.destroy();
  }

  bool await_ready() const noexcept { return handle.done(); }
  void await_suspend(std::coroutine_handle<>) const noexcept {}
  void await_resume() {
    if (handle.promise().error) std::rethrow_exception(handle.promise().error);
  }
};

struct client_handlers {
  struct builtins_impl {
    client_task<void> empty() { co_return; }
    client_task<void> set_bool(client::types::builtin_bool const&) { co_return; }
    client_task<void> set_bool_reply(client::types::builtin_bool const&) { co_return; }
    client_task<client::types::builtin_bool> get_bool() { co_return true; }
    client_task<client::types::builtin_bool> echo_bool(client::types::builtin_bool const& value) { co_return value; }
    client_task<void> set_bytes(client::types::builtin_bytes const&) { co_return; }
    client_task<void> set_bytes_reply(client::types::builtin_bytes const&) { co_return; }
    client_task<client::types::builtin_bytes> get_bytes() { co_return client::types::builtin_bytes{1, 2, 3}; }
    client_task<client::types::builtin_bytes> echo_bytes(client::types::builtin_bytes const& value) { co_return value; }
    client_task<void> set_f32(client::types::builtin_f32 const&) { co_return; }
    client_task<void> set_f32_reply(client::types::builtin_f32 const&) { co_return; }
    client_task<client::types::builtin_f32> get_f32() { co_return 1.5f; }
    client_task<client::types::builtin_f32> echo_f32(client::types::builtin_f32 const& value) { co_return value; }
    client_task<void> set_f64(client::types::builtin_f64 const&) { co_return; }
    client_task<void> set_f64_reply(client::types::builtin_f64 const&) { co_return; }
    client_task<client::types::builtin_f64> get_f64() { co_return 2.5; }
    client_task<client::types::builtin_f64> echo_f64(client::types::builtin_f64 const& value) { co_return value; }
    client_task<void> set_i16(client::types::builtin_i16 const&) { co_return; }
    client_task<void> set_i16_reply(client::types::builtin_i16 const&) { co_return; }
    client_task<client::types::builtin_i16> get_i16() { co_return -16; }
    client_task<client::types::builtin_i16> echo_i16(client::types::builtin_i16 const& value) { co_return value; }
    client_task<void> set_i32(client::types::builtin_i32 const&) { co_return; }
    client_task<void> set_i32_reply(client::types::builtin_i32 const&) { co_return; }
    client_task<client::types::builtin_i32> get_i32() { co_return -32; }
    client_task<client::types::builtin_i32> echo_i32(client::types::builtin_i32 const& value) { co_return value; }
    client_task<void> set_i64(client::types::builtin_i64 const&) { co_return; }
    client_task<void> set_i64_reply(client::types::builtin_i64 const&) { co_return; }
    client_task<client::types::builtin_i64> get_i64() { co_return -64; }
    client_task<client::types::builtin_i64> echo_i64(client::types::builtin_i64 const& value) { co_return value; }
    client_task<void> set_i8(client::types::builtin_i8 const&) { co_return; }
    client_task<void> set_i8_reply(client::types::builtin_i8 const&) { co_return; }
    client_task<client::types::builtin_i8> get_i8() { co_return -8; }
    client_task<client::types::builtin_i8> echo_i8(client::types::builtin_i8 const& value) { co_return value; }
    client_task<void> set_string(client::types::builtin_string const&) { co_return; }
    client_task<void> set_string_reply(client::types::builtin_string const&) { co_return; }
    client_task<client::types::builtin_string> get_string() { co_return "client"; }
    client_task<client::types::builtin_string> echo_string(client::types::builtin_string const& value) { co_return value; }
    client_task<void> set_u16(client::types::builtin_u16 const&) { co_return; }
    client_task<void> set_u16_reply(client::types::builtin_u16 const&) { co_return; }
    client_task<client::types::builtin_u16> get_u16() { co_return 7; }
    client_task<client::types::builtin_u16> echo_u16(client::types::builtin_u16 const& value) { co_return value; }
    client_task<void> set_u32(client::types::builtin_u32 const&) { co_return; }
    client_task<void> set_u32_reply(client::types::builtin_u32 const&) { co_return; }
    client_task<client::types::builtin_u32> get_u32() { co_return 32; }
    client_task<client::types::builtin_u32> echo_u32(client::types::builtin_u32 const& value) { co_return value; }
    client_task<void> set_u64(client::types::builtin_u64 const&) { co_return; }
    client_task<void> set_u64_reply(client::types::builtin_u64 const&) { co_return; }
    client_task<client::types::builtin_u64> get_u64() { co_return 64; }
    client_task<client::types::builtin_u64> echo_u64(client::types::builtin_u64 const& value) { co_return value; }
    client_task<void> set_u8(client::types::builtin_u8 const&) { co_return; }
    client_task<void> set_u8_reply(client::types::builtin_u8 const&) { co_return; }
    client_task<client::types::builtin_u8> get_u8() { co_return 8; }
    client_task<client::types::builtin_u8> echo_u8(client::types::builtin_u8 const& value) { co_return value; }
  };

  struct user_impl {
    client_task<void> set_struct(client::types::struct_type const&) { co_return; }
    client_task<void> set_struct_reply(client::types::struct_type const&) { co_return; }
    client_task<client::types::struct_type> get_struct() { co_return client::types::struct_type{"client", 1}; }
    client_task<client::types::struct_type> echo_struct(client::types::struct_type const& value) { co_return value; }
    client_task<void> set_enum(client::types::enum_type const&) { co_return; }
    client_task<void> set_enum_reply(client::types::enum_type const&) { co_return; }
    client_task<client::types::enum_type> get_enum() { co_return client::types::enum_type::alpha; }
    client_task<client::types::enum_type> echo_enum(client::types::enum_type const& value) { co_return value; }
    client_task<void> set_alternative(client::types::alternative const&) { co_return; }
    client_task<void> set_alternative_reply(client::types::alternative const&) { co_return; }
    client_task<client::types::alternative> get_alternative() { co_return client::types::struct_type{"client", 1}; }
    client_task<client::types::alternative> echo_alternative(client::types::alternative const& value) { co_return value; }
    client_task<void> set_list(client::config::list_type<client::types::builtin_string> const&) { co_return; }
    client_task<void> set_list_reply(client::config::list_type<client::types::builtin_string> const&) { co_return; }
    client_task<client::config::list_type<client::types::builtin_string>> get_list() { co_return client::config::list_type<client::types::builtin_string>{"c"}; }
    client_task<client::config::list_type<client::types::builtin_string>> echo_list(client::config::list_type<client::types::builtin_string> const& value) { co_return value; }
    client_task<void> set_list_struct(client::config::list_type<client::types::struct_type> const&) { co_return; }
    client_task<void> set_list_struct_reply(client::config::list_type<client::types::struct_type> const&) { co_return; }
    client_task<client::config::list_type<client::types::struct_type>> get_list_struct() { co_return client::config::list_type<client::types::struct_type>{{"c", 1}}; }
    client_task<client::config::list_type<client::types::struct_type>> echo_list_struct(client::config::list_type<client::types::struct_type> const& value) { co_return value; }
    client_task<void> set_map(client::config::map_type<client::types::builtin_string, client::types::builtin_i32> const&) { co_return; }
    client_task<void> set_map_reply(client::config::map_type<client::types::builtin_string, client::types::builtin_i32> const&) { co_return; }
    client_task<client::config::map_type<client::types::builtin_string, client::types::builtin_i32>> get_map() { co_return client::config::map_type<client::types::builtin_string, client::types::builtin_i32>{{"c", 1}}; }
    client_task<client::config::map_type<client::types::builtin_string, client::types::builtin_i32>> echo_map(client::config::map_type<client::types::builtin_string, client::types::builtin_i32> const& value) { co_return value; }
    client_task<void> set_map_list_enum(client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>> const&) { co_return; }
    client_task<void> set_map_list_enum_reply(client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>> const&) { co_return; }
    client_task<client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>>> get_map_list_enum() { co_return client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>>{{"c", {client::types::enum_type::alpha}}}; }
    client_task<client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>>> echo_map_list_enum(client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>> const& value) { co_return value; }
    client_task<void> set_set(client::config::set_type<client::types::builtin_string> const&) { co_return; }
    client_task<void> set_set_reply(client::config::set_type<client::types::builtin_string> const&) { co_return; }
    client_task<client::config::set_type<client::types::builtin_string>> get_set() { co_return client::config::set_type<client::types::builtin_string>{"c"}; }
    client_task<client::config::set_type<client::types::builtin_string>> echo_set(client::config::set_type<client::types::builtin_string> const& value) { co_return value; }
  };

  builtins_impl builtins_storage;
  user_impl user_storage;

  constexpr builtins_impl& builtins() { return builtins_storage; }
  constexpr user_impl& user_defined() { return user_storage; }
};
