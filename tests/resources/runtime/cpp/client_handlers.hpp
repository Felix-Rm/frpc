#pragma once

#include "client_inbound_api.hpp"

struct client_handlers : client::inbound::inbound_api {
  struct builtins_impl : client::inbound::inbound_api::builtins {
    client::types::builtin_u16 last_u16{};
    constexpr void empty() override {}
    constexpr void set_bool(client::types::builtin_bool const&) override {}
    constexpr void set_bool_reply(client::types::builtin_bool const&) override {}
    constexpr client::types::builtin_bool get_bool() override { return true; }
    constexpr client::types::builtin_bool echo_bool(client::types::builtin_bool const& value) override { return value; }
    constexpr void set_bytes(client::types::builtin_bytes const&) override {}
    constexpr void set_bytes_reply(client::types::builtin_bytes const&) override {}
    constexpr client::types::builtin_bytes get_bytes() override { return {1, 2, 3}; }
    constexpr client::types::builtin_bytes echo_bytes(client::types::builtin_bytes const& value) override { return value; }
    constexpr void set_f32(client::types::builtin_f32 const&) override {}
    constexpr void set_f32_reply(client::types::builtin_f32 const&) override {}
    constexpr client::types::builtin_f32 get_f32() override { return 1.5f; }
    constexpr client::types::builtin_f32 echo_f32(client::types::builtin_f32 const& value) override { return value; }
    constexpr void set_f64(client::types::builtin_f64 const&) override {}
    constexpr void set_f64_reply(client::types::builtin_f64 const&) override {}
    constexpr client::types::builtin_f64 get_f64() override { return 2.5; }
    constexpr client::types::builtin_f64 echo_f64(client::types::builtin_f64 const& value) override { return value; }
    constexpr void set_i16(client::types::builtin_i16 const&) override {}
    constexpr void set_i16_reply(client::types::builtin_i16 const&) override {}
    constexpr client::types::builtin_i16 get_i16() override { return -16; }
    constexpr client::types::builtin_i16 echo_i16(client::types::builtin_i16 const& value) override { return value; }
    constexpr void set_i32(client::types::builtin_i32 const&) override {}
    constexpr void set_i32_reply(client::types::builtin_i32 const&) override {}
    constexpr client::types::builtin_i32 get_i32() override { return -32; }
    constexpr client::types::builtin_i32 echo_i32(client::types::builtin_i32 const& value) override { return value; }
    constexpr void set_i64(client::types::builtin_i64 const&) override {}
    constexpr void set_i64_reply(client::types::builtin_i64 const&) override {}
    constexpr client::types::builtin_i64 get_i64() override { return -64; }
    constexpr client::types::builtin_i64 echo_i64(client::types::builtin_i64 const& value) override { return value; }
    constexpr void set_i8(client::types::builtin_i8 const&) override {}
    constexpr void set_i8_reply(client::types::builtin_i8 const&) override {}
    constexpr client::types::builtin_i8 get_i8() override { return -8; }
    constexpr client::types::builtin_i8 echo_i8(client::types::builtin_i8 const& value) override { return value; }
    constexpr void set_string(client::types::builtin_string const&) override {}
    constexpr void set_string_reply(client::types::builtin_string const&) override {}
    constexpr client::types::builtin_string get_string() override { return "client"; }
    constexpr client::types::builtin_string echo_string(client::types::builtin_string const& value) override { return value; }
    constexpr void set_u16(client::types::builtin_u16 const& value) override { last_u16 = value; }
    constexpr void set_u16_reply(client::types::builtin_u16 const& value) override { last_u16 = value; }
    constexpr client::types::builtin_u16 get_u16() override { return 7; }
    constexpr client::types::builtin_u16 echo_u16(client::types::builtin_u16 const& value) override { return value; }
    constexpr void set_u32(client::types::builtin_u32 const&) override {}
    constexpr void set_u32_reply(client::types::builtin_u32 const&) override {}
    constexpr client::types::builtin_u32 get_u32() override { return 32; }
    constexpr client::types::builtin_u32 echo_u32(client::types::builtin_u32 const& value) override { return value; }
    constexpr void set_u64(client::types::builtin_u64 const&) override {}
    constexpr void set_u64_reply(client::types::builtin_u64 const&) override {}
    constexpr client::types::builtin_u64 get_u64() override { return 64; }
    constexpr client::types::builtin_u64 echo_u64(client::types::builtin_u64 const& value) override { return value; }
    constexpr void set_u8(client::types::builtin_u8 const&) override {}
    constexpr void set_u8_reply(client::types::builtin_u8 const&) override {}
    constexpr client::types::builtin_u8 get_u8() override { return 8; }
    constexpr client::types::builtin_u8 echo_u8(client::types::builtin_u8 const& value) override { return value; }
  };

  struct user_impl : client::inbound::inbound_api::user_defined {
    constexpr void set_struct(client::types::struct_type const&) override {}
    constexpr void set_struct_reply(client::types::struct_type const&) override {}
    constexpr client::types::struct_type get_struct() override { return {"client", 1}; }
    constexpr client::types::struct_type echo_struct(client::types::struct_type const& value) override { return value; }
    constexpr void set_enum(client::types::enum_type const&) override {}
    constexpr void set_enum_reply(client::types::enum_type const&) override {}
    constexpr client::types::enum_type get_enum() override { return client::types::enum_type::alpha; }
    constexpr client::types::enum_type echo_enum(client::types::enum_type const& value) override { return value; }
    constexpr void set_alternative(client::types::alternative const&) override {}
    constexpr void set_alternative_reply(client::types::alternative const&) override {}
    constexpr client::types::alternative get_alternative() override { return client::types::struct_type{"client", 1}; }
    constexpr client::types::alternative echo_alternative(client::types::alternative const& value) override { return value; }
    constexpr void set_list(client::config::list_type<client::types::builtin_string> const&) override {}
    constexpr void set_list_reply(client::config::list_type<client::types::builtin_string> const&) override {}
    constexpr client::config::list_type<client::types::builtin_string> get_list() override { return {"c"}; }
    constexpr client::config::list_type<client::types::builtin_string> echo_list(client::config::list_type<client::types::builtin_string> const& value) override { return value; }
    constexpr void set_list_struct(client::config::list_type<client::types::struct_type> const&) override {}
    constexpr void set_list_struct_reply(client::config::list_type<client::types::struct_type> const&) override {}
    constexpr client::config::list_type<client::types::struct_type> get_list_struct() override { return {{"c", 1}}; }
    constexpr client::config::list_type<client::types::struct_type> echo_list_struct(client::config::list_type<client::types::struct_type> const& value) override { return value; }
    constexpr void set_map(client::config::map_type<client::types::builtin_string, client::types::builtin_i32> const&) override {}
    constexpr void set_map_reply(client::config::map_type<client::types::builtin_string, client::types::builtin_i32> const&) override {}
    constexpr client::config::map_type<client::types::builtin_string, client::types::builtin_i32> get_map() override { return {{"c", 1}}; }
    constexpr client::config::map_type<client::types::builtin_string, client::types::builtin_i32> echo_map(client::config::map_type<client::types::builtin_string, client::types::builtin_i32> const& value) override { return value; }
    constexpr void set_map_list_enum(client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>> const&) override {}
    constexpr void set_map_list_enum_reply(client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>> const&) override {}
    constexpr client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>> get_map_list_enum() override {
      return {{"c", {client::types::enum_type::alpha}}};
    }
    constexpr client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>> echo_map_list_enum(client::config::map_type<client::types::builtin_string, client::config::list_type<client::types::enum_type>> const& value) override { return value; }
  };

  builtins_impl builtins_storage;
  user_impl user_storage;

  constexpr class builtins& builtins() override { return builtins_storage; }
  constexpr class user_defined& user_defined() override { return user_storage; }
};
