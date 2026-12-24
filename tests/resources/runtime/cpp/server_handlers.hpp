#pragma once

#include "server_inbound_api.hpp"

struct server_handlers : server::inbound::inbound_api {
  struct builtins_impl : server::inbound::inbound_api::builtins {
    server::types::builtin_u16 last_u16{};
    constexpr void empty() override {}
    constexpr void set_bool(server::types::builtin_bool const&) override {}
    constexpr void set_bool_reply(server::types::builtin_bool const&) override {}
    constexpr server::types::builtin_bool get_bool() override { return true; }
    constexpr server::types::builtin_bool echo_bool(server::types::builtin_bool const& value) override { return value; }
    constexpr void set_bytes(server::types::builtin_bytes const&) override {}
    constexpr void set_bytes_reply(server::types::builtin_bytes const&) override {}
    constexpr server::types::builtin_bytes get_bytes() override { return {1, 2, 3}; }
    constexpr server::types::builtin_bytes echo_bytes(server::types::builtin_bytes const& value) override { return value; }
    constexpr void set_f32(server::types::builtin_f32 const&) override {}
    constexpr void set_f32_reply(server::types::builtin_f32 const&) override {}
    constexpr server::types::builtin_f32 get_f32() override { return 1.5f; }
    constexpr server::types::builtin_f32 echo_f32(server::types::builtin_f32 const& value) override { return value; }
    constexpr void set_f64(server::types::builtin_f64 const&) override {}
    constexpr void set_f64_reply(server::types::builtin_f64 const&) override {}
    constexpr server::types::builtin_f64 get_f64() override { return 2.5; }
    constexpr server::types::builtin_f64 echo_f64(server::types::builtin_f64 const& value) override { return value; }
    constexpr void set_i16(server::types::builtin_i16 const&) override {}
    constexpr void set_i16_reply(server::types::builtin_i16 const&) override {}
    constexpr server::types::builtin_i16 get_i16() override { return -16; }
    constexpr server::types::builtin_i16 echo_i16(server::types::builtin_i16 const& value) override { return value; }
    constexpr void set_i32(server::types::builtin_i32 const&) override {}
    constexpr void set_i32_reply(server::types::builtin_i32 const&) override {}
    constexpr server::types::builtin_i32 get_i32() override { return -32; }
    constexpr server::types::builtin_i32 echo_i32(server::types::builtin_i32 const& value) override { return value; }
    constexpr void set_i64(server::types::builtin_i64 const&) override {}
    constexpr void set_i64_reply(server::types::builtin_i64 const&) override {}
    constexpr server::types::builtin_i64 get_i64() override { return -64; }
    constexpr server::types::builtin_i64 echo_i64(server::types::builtin_i64 const& value) override { return value; }
    constexpr void set_i8(server::types::builtin_i8 const&) override {}
    constexpr void set_i8_reply(server::types::builtin_i8 const&) override {}
    constexpr server::types::builtin_i8 get_i8() override { return -8; }
    constexpr server::types::builtin_i8 echo_i8(server::types::builtin_i8 const& value) override { return value; }
    constexpr void set_string(server::types::builtin_string const&) override {}
    constexpr void set_string_reply(server::types::builtin_string const&) override {}
    constexpr server::types::builtin_string get_string() override { return "hello"; }
    constexpr server::types::builtin_string echo_string(server::types::builtin_string const& value) override { return value; }
    constexpr void set_u16(server::types::builtin_u16 const& value) override { last_u16 = value; }
    constexpr void set_u16_reply(server::types::builtin_u16 const& value) override { last_u16 = value; }
    constexpr server::types::builtin_u16 get_u16() override { return 42; }
    constexpr server::types::builtin_u16 echo_u16(server::types::builtin_u16 const& value) override { return value; }
    constexpr void set_u32(server::types::builtin_u32 const&) override {}
    constexpr void set_u32_reply(server::types::builtin_u32 const&) override {}
    constexpr server::types::builtin_u32 get_u32() override { return 32; }
    constexpr server::types::builtin_u32 echo_u32(server::types::builtin_u32 const& value) override { return value; }
    constexpr void set_u64(server::types::builtin_u64 const&) override {}
    constexpr void set_u64_reply(server::types::builtin_u64 const&) override {}
    constexpr server::types::builtin_u64 get_u64() override { return 64; }
    constexpr server::types::builtin_u64 echo_u64(server::types::builtin_u64 const& value) override { return value; }
    constexpr void set_u8(server::types::builtin_u8 const&) override {}
    constexpr void set_u8_reply(server::types::builtin_u8 const&) override {}
    constexpr server::types::builtin_u8 get_u8() override { return 8; }
    constexpr server::types::builtin_u8 echo_u8(server::types::builtin_u8 const& value) override { return value; }
  };

  struct user_impl : server::inbound::inbound_api::user_defined {
    constexpr void set_struct(server::types::struct_type const&) override {}
    constexpr void set_struct_reply(server::types::struct_type const&) override {}
    constexpr server::types::struct_type get_struct() override { return {"tok", 99}; }
    constexpr server::types::struct_type echo_struct(server::types::struct_type const& value) override { return value; }
    constexpr void set_enum(server::types::enum_type const&) override {}
    constexpr void set_enum_reply(server::types::enum_type const&) override {}
    constexpr server::types::enum_type get_enum() override { return server::types::enum_type::alpha; }
    constexpr server::types::enum_type echo_enum(server::types::enum_type const& value) override { return value; }
    constexpr void set_alternative(server::types::alternative const&) override {}
    constexpr void set_alternative_reply(server::types::alternative const&) override {}
    constexpr server::types::alternative get_alternative() override { return server::types::struct_type{"tok", 99}; }
    constexpr server::types::alternative echo_alternative(server::types::alternative const& value) override { return value; }
    constexpr void set_list(server::config::list_type<server::types::builtin_string> const&) override {}
    constexpr void set_list_reply(server::config::list_type<server::types::builtin_string> const&) override {}
    constexpr server::config::list_type<server::types::builtin_string> get_list() override { return {"a", "b"}; }
    constexpr server::config::list_type<server::types::builtin_string> echo_list(server::config::list_type<server::types::builtin_string> const& value) override { return value; }
    constexpr void set_list_struct(server::config::list_type<server::types::struct_type> const&) override {}
    constexpr void set_list_struct_reply(server::config::list_type<server::types::struct_type> const&) override {}
    constexpr server::config::list_type<server::types::struct_type> get_list_struct() override { return {{"t", 3}}; }
    constexpr server::config::list_type<server::types::struct_type> echo_list_struct(server::config::list_type<server::types::struct_type> const& value) override { return value; }
    constexpr void set_map(server::config::map_type<server::types::builtin_string, server::types::builtin_i32> const&) override {}
    constexpr void set_map_reply(server::config::map_type<server::types::builtin_string, server::types::builtin_i32> const&) override {}
    constexpr server::config::map_type<server::types::builtin_string, server::types::builtin_i32> get_map() override { return {{"k", 7}}; }
    constexpr server::config::map_type<server::types::builtin_string, server::types::builtin_i32> echo_map(server::config::map_type<server::types::builtin_string, server::types::builtin_i32> const& value) override { return value; }
    constexpr void set_map_list_enum(server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>> const&) override {}
    constexpr void set_map_list_enum_reply(server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>> const&) override {}
    constexpr server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>> get_map_list_enum() override {
      return {{"s", {server::types::enum_type::alpha, server::types::enum_type::beta}}};
    }
    constexpr server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>> echo_map_list_enum(server::config::map_type<server::types::builtin_string, server::config::list_type<server::types::enum_type>> const& value) override { return value; }
  };

  builtins_impl builtins_storage;
  user_impl user_storage;

  constexpr class builtins& builtins() override { return builtins_storage; }
  constexpr class user_defined& user_defined() override { return user_storage; }
};
