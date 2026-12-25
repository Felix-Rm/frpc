#pragma once

#include "server_inbound_api.hpp"

#include <coroutine>
#include <exception>
#include <utility>

template <typename T>
struct server_task {
  struct promise_type {
    T value{};
    std::exception_ptr error{};

    server_task get_return_object() { return server_task{std::coroutine_handle<promise_type>::from_promise(*this)}; }
    std::suspend_never initial_suspend() noexcept { return {}; }
    std::suspend_always final_suspend() noexcept { return {}; }
    void return_value(T next) { value = server::config::move(next); }
    void unhandled_exception() { error = std::current_exception(); }
  };

  std::coroutine_handle<promise_type> handle{};

  server_task() = default;
  explicit server_task(std::coroutine_handle<promise_type> handle) : handle(handle) {}
  server_task(server_task&& other) noexcept : handle(std::exchange(other.handle, {})) {}
  server_task(server_task const&) = delete;
  server_task& operator=(server_task&&) = delete;
  server_task& operator=(server_task const&) = delete;
  ~server_task() {
    if (handle) handle.destroy();
  }

  bool await_ready() const noexcept { return handle.done(); }
  void await_suspend(std::coroutine_handle<>) const noexcept {}
  T await_resume() {
    if (handle.promise().error) std::rethrow_exception(handle.promise().error);
    return server::config::move(handle.promise().value);
  }
};

template <>
struct server_task<void> {
  struct promise_type {
    std::exception_ptr error{};

    server_task get_return_object() { return server_task{std::coroutine_handle<promise_type>::from_promise(*this)}; }
    std::suspend_never initial_suspend() noexcept { return {}; }
    std::suspend_always final_suspend() noexcept { return {}; }
    void return_void() {}
    void unhandled_exception() { error = std::current_exception(); }
  };

  std::coroutine_handle<promise_type> handle{};

  server_task() = default;
  explicit server_task(std::coroutine_handle<promise_type> handle) : handle(handle) {}
  server_task(server_task&& other) noexcept : handle(std::exchange(other.handle, {})) {}
  server_task(server_task const&) = delete;
  server_task& operator=(server_task&&) = delete;
  server_task& operator=(server_task const&) = delete;
  ~server_task() {
    if (handle) handle.destroy();
  }

  bool await_ready() const noexcept { return handle.done(); }
  void await_suspend(std::coroutine_handle<>) const noexcept {}
  void await_resume() {
    if (handle.promise().error) std::rethrow_exception(handle.promise().error);
  }
};

struct server_handlers {
  struct builtins_impl {
    server::types::builtin_u16 last_u16{};
    server_task<void> empty() { co_return; }
    server_task<void> set_bool(server::types::builtin_bool const&) { co_return; }
    server_task<void> set_bool_reply(server::types::builtin_bool const&) { co_return; }
    server_task<server::types::builtin_bool> get_bool() { co_return true; }
    server_task<server::types::builtin_bool> echo_bool(server::types::builtin_bool const& value) { co_return value; }
    server_task<void> set_bytes(server::types::builtin_bytes const&) { co_return; }
    server_task<void> set_bytes_reply(server::types::builtin_bytes const&) { co_return; }
    server_task<server::types::builtin_bytes> get_bytes() { co_return server::types::builtin_bytes{1, 2, 3}; }
    server_task<server::types::builtin_bytes> echo_bytes(server::types::builtin_bytes const& value) { co_return value; }
    server_task<void> set_f32(server::types::builtin_f32 const&) { co_return; }
    server_task<void> set_f32_reply(server::types::builtin_f32 const&) { co_return; }
    server_task<server::types::builtin_f32> get_f32() { co_return 1.5f; }
    server_task<server::types::builtin_f32> echo_f32(server::types::builtin_f32 const& value) { co_return value; }
    server_task<void> set_f64(server::types::builtin_f64 const&) { co_return; }
    server_task<void> set_f64_reply(server::types::builtin_f64 const&) { co_return; }
    server_task<server::types::builtin_f64> get_f64() { co_return 2.5; }
    server_task<server::types::builtin_f64> echo_f64(server::types::builtin_f64 const& value) { co_return value; }
    server_task<void> set_i16(server::types::builtin_i16 const&) { co_return; }
    server_task<void> set_i16_reply(server::types::builtin_i16 const&) { co_return; }
    server_task<server::types::builtin_i16> get_i16() { co_return -16; }
    server_task<server::types::builtin_i16> echo_i16(server::types::builtin_i16 const& value) { co_return value; }
    server_task<void> set_i32(server::types::builtin_i32 const&) { co_return; }
    server_task<void> set_i32_reply(server::types::builtin_i32 const&) { co_return; }
    server_task<server::types::builtin_i32> get_i32() { co_return -32; }
    server_task<server::types::builtin_i32> echo_i32(server::types::builtin_i32 const& value) { co_return value; }
    server_task<void> set_i64(server::types::builtin_i64 const&) { co_return; }
    server_task<void> set_i64_reply(server::types::builtin_i64 const&) { co_return; }
    server_task<server::types::builtin_i64> get_i64() { co_return -64; }
    server_task<server::types::builtin_i64> echo_i64(server::types::builtin_i64 const& value) { co_return value; }
    server_task<void> set_i8(server::types::builtin_i8 const&) { co_return; }
    server_task<void> set_i8_reply(server::types::builtin_i8 const&) { co_return; }
    server_task<server::types::builtin_i8> get_i8() { co_return -8; }
    server_task<server::types::builtin_i8> echo_i8(server::types::builtin_i8 const& value) { co_return value; }
    server_task<void> set_string(server::types::builtin_string const&) { co_return; }
    server_task<void> set_string_reply(server::types::builtin_string const&) { co_return; }
    server_task<server::types::builtin_string> get_string() { co_return "hello"; }
    server_task<server::types::builtin_string> echo_string(server::types::builtin_string const& value) { co_return value; }
    server_task<void> set_u16(server::types::builtin_u16 const& value) {
      last_u16 = value;
      co_return;
    }
    server_task<void> set_u16_reply(server::types::builtin_u16 const& value) {
      last_u16 = value;
      co_return;
    }
    server_task<server::types::builtin_u16> get_u16() { co_return 42; }
    server_task<server::types::builtin_u16> echo_u16(server::types::builtin_u16 const& value) { co_return value; }
    server_task<void> set_u32(server::types::builtin_u32 const&) { co_return; }
    server_task<void> set_u32_reply(server::types::builtin_u32 const&) { co_return; }
    server_task<server::types::builtin_u32> get_u32() { co_return 32; }
    server_task<server::types::builtin_u32> echo_u32(server::types::builtin_u32 const& value) { co_return value; }
    server_task<void> set_u64(server::types::builtin_u64 const&) { co_return; }
    server_task<void> set_u64_reply(server::types::builtin_u64 const&) { co_return; }
    server_task<server::types::builtin_u64> get_u64() { co_return 64; }
    server_task<server::types::builtin_u64> echo_u64(server::types::builtin_u64 const& value) { co_return value; }
    server_task<void> set_u8(server::types::builtin_u8 const&) { co_return; }
    server_task<void> set_u8_reply(server::types::builtin_u8 const&) { co_return; }
    server_task<server::types::builtin_u8> get_u8() { co_return 8; }
    server_task<server::types::builtin_u8> echo_u8(server::types::builtin_u8 const& value) { co_return value; }
  };

  struct user_impl {
    server_task<void> set_struct(server::types::struct_type const&) { co_return; }
    server_task<void> set_struct_reply(server::types::struct_type const&) { co_return; }
    server_task<server::types::struct_type> get_struct() { co_return server::types::struct_type{"tok", 99}; }
    server_task<server::types::struct_type> echo_struct(server::types::struct_type const& value) { co_return value; }
    server_task<void> set_enum(server::types::enum_type const&) { co_return; }
    server_task<void> set_enum_reply(server::types::enum_type const&) { co_return; }
    server_task<server::types::enum_type> get_enum() { co_return server::types::enum_type::alpha; }
    server_task<server::types::enum_type> echo_enum(server::types::enum_type const& value) { co_return value; }
    server_task<void> set_alternative(server::types::alternative const&) { co_return; }
    server_task<void> set_alternative_reply(server::types::alternative const&) { co_return; }
    server_task<server::types::alternative> get_alternative() { co_return server::types::struct_type{"tok", 99}; }
    server_task<server::types::alternative> echo_alternative(server::types::alternative const& value) { co_return value; }
    server_task<void> set_list(server::config::list_type<server::types::builtin_string> const&) { co_return; }
    server_task<void> set_list_reply(server::config::list_type<server::types::builtin_string> const&) { co_return; }
    server_task<server::config::list_type<server::types::builtin_string>> get_list() { co_return server::config::list_type<server::types::builtin_string>{"a", "b"}; }
    server_task<server::config::list_type<server::types::builtin_string>> echo_list(server::config::list_type<server::types::builtin_string> const& value) { co_return value; }
    server_task<void> set_list_struct(server::config::list_type<server::types::struct_type> const&) { co_return; }
    server_task<void> set_list_struct_reply(server::config::list_type<server::types::struct_type> const&) { co_return; }
    server_task<server::config::list_type<server::types::struct_type>> get_list_struct() { co_return server::config::list_type<server::types::struct_type>{{"t", 3}}; }
    server_task<server::config::list_type<server::types::struct_type>> echo_list_struct(server::config::list_type<server::types::struct_type> const& value) { co_return value; }
    server_task<void> set_map(server::config::map_type<server::types::builtin_string, server::types::builtin_i32> const&) { co_return; }
    server_task<void> set_map_reply(server::config::map_type<server::types::builtin_string, server::types::builtin_i32> const&) { co_return; }
    server_task<server::config::map_type<server::types::builtin_string, server::types::builtin_i32>> get_map() { co_return server::config::map_type<server::types::builtin_string, server::types::builtin_i32>{{"k", 7}}; }
    server_task<server::config::map_type<server::types::builtin_string, server::types::builtin_i32>> echo_map(server::config::map_type<server::types::builtin_string, server::types::builtin_i32> const& value) { co_return value; }
    server_task<void> set_map_list_enum(server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>> const&) { co_return; }
    server_task<void> set_map_list_enum_reply(server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>> const&) { co_return; }
    server_task<server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>>> get_map_list_enum() { co_return server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>>{{"s", {server::types::enum_type::alpha, server::types::enum_type::beta}}}; }
    server_task<server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>>> echo_map_list_enum(server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>> const& value) { co_return value; }
    server_task<void> set_set(server::config::set_type<server::types::builtin_string> const&) { co_return; }
    server_task<void> set_set_reply(server::config::set_type<server::types::builtin_string> const&) { co_return; }
    server_task<server::config::set_type<server::types::builtin_string>> get_set() { co_return server::config::set_type<server::types::builtin_string>{"a", "b"}; }
    server_task<server::config::set_type<server::types::builtin_string>> echo_set(server::config::set_type<server::types::builtin_string> const& value) { co_return value; }
  };

  builtins_impl builtins_storage;
  user_impl user_storage;

  constexpr builtins_impl& builtins() { return builtins_storage; }
  constexpr user_impl& user_defined() { return user_storage; }
};
