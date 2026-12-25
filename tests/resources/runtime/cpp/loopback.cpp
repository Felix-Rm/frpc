#include "client_codec.hpp"
#include "client_connector.hpp"
#include "client_handlers.hpp"
#include "client_outbound_api.hpp"
#include "server_codec.hpp"
#include "server_connector.hpp"
#include "server_handlers.hpp"
#include "server_outbound_api.hpp"

#include <coroutine>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>

static client::connector::connector* client_conn = nullptr;
static server::connector::connector* server_conn = nullptr;
static std::coroutine_handle<> pump_waiter{};
static int fails = 0;

struct YieldToPump {
  bool await_ready() const noexcept { return false; }
  void await_suspend(std::coroutine_handle<> handle) { pump_waiter = handle; }
  void await_resume() const noexcept {}
};

struct ClientWrite {
  bool pending = false;
  client::config::size_type size = 0;
  client::config::result_source_type<client::config::size_type> source;
};

struct ServerWrite {
  bool pending = false;
  server::config::size_type size = 0;
  server::config::result_source_type<server::config::size_type> source;
};

static std::vector<std::uint8_t> client_inbox;
static std::vector<std::uint8_t> server_inbox;
static ClientWrite client_write_wait;
static ServerWrite server_write_wait;

struct LoopTask {
  struct promise_type {
    LoopTask get_return_object() { return LoopTask{std::coroutine_handle<promise_type>::from_promise(*this)}; }
    std::suspend_never initial_suspend() noexcept { return {}; }
    std::suspend_always final_suspend() noexcept { return {}; }
    void return_void() {}
    void unhandled_exception() {
      try {
        throw;
      } catch (client::config::error_type err) {
        std::cerr << "unexpected error " << static_cast<int>(err) << "\n";
        ++fails;
      } catch (server::config::error_type err) {
        std::cerr << "unexpected server error " << static_cast<int>(err) << "\n";
        ++fails;
      } catch (...) {
        std::cerr << "unexpected exception\n";
        ++fails;
      }
    }
  };

  std::coroutine_handle<promise_type> handle{};

  explicit LoopTask(std::coroutine_handle<promise_type> handle) : handle(handle) {}
  LoopTask(LoopTask&& other) noexcept : handle(std::exchange(other.handle, {})) {}
  LoopTask(LoopTask const&) = delete;
  LoopTask& operator=(LoopTask const&) = delete;
  LoopTask& operator=(LoopTask&&) = delete;
  ~LoopTask() {
    if (handle) handle.destroy();
  }

  bool done() const { return !handle || handle.done(); }
};

static void check(bool ok, char const* msg) {
  if (!ok) {
    std::cerr << "FAIL " << msg << "\n";
    ++fails;
  }
}

static void resume_transport();

static void push_client_inbox() {
  if (client_conn == nullptr || client_inbox.empty()) return;
  client::config::message_buffer_type incoming;
  if (!incoming.resize(static_cast<client::config::size_type>(client_inbox.size()))) return;
  client::config::copy_bytes(incoming.data(), client_inbox.data(), incoming.size());
  auto n = client_conn->receive_data(incoming.const_view(0, incoming.size()));
  if (n != 0) client_inbox.erase(client_inbox.begin(), client_inbox.begin() + static_cast<std::ptrdiff_t>(n));
}

static void push_server_inbox() {
  if (server_conn == nullptr || server_inbox.empty()) return;
  server::config::message_buffer_type incoming;
  if (!incoming.resize(static_cast<server::config::size_type>(server_inbox.size()))) return;
  server::config::copy_bytes(incoming.data(), server_inbox.data(), incoming.size());
  auto n = server_conn->receive_data(incoming.const_view(0, incoming.size()));
  if (n != 0) server_inbox.erase(server_inbox.begin(), server_inbox.begin() + static_cast<std::ptrdiff_t>(n));
}

static auto client_write(client::config::message_buffer_type::const_view_type span) {
  auto parts = client::config::make_result<client::config::size_type>();
  server_inbox.insert(server_inbox.end(), span.data(), span.data() + span.size());
  client_write_wait.pending = true;
  client_write_wait.size = span.size();
  client_write_wait.source = client::config::move(parts.source);
  return client::config::result_to_native_async(client::config::move(parts.sink));
}

static auto server_write(server::config::message_buffer_type::const_view_type span) {
  auto parts = server::config::make_result<server::config::size_type>();
  client_inbox.insert(client_inbox.end(), span.data(), span.data() + span.size());
  server_write_wait.pending = true;
  server_write_wait.size = span.size();
  server_write_wait.source = server::config::move(parts.source);
  return server::config::result_to_native_async(server::config::move(parts.sink));
}

static void resume_transport() {
  for (int i = 0; i < 64; ++i) {
    bool progress = false;
    if (client_write_wait.pending) {
      client_write_wait.pending = false;
      client_write_wait.source.set_value(client_write_wait.size);
      progress = true;
    }
    if (server_write_wait.pending) {
      server_write_wait.pending = false;
      server_write_wait.source.set_value(server_write_wait.size);
      progress = true;
    }
    auto client_before = client_inbox.size();
    auto server_before = server_inbox.size();
    push_client_inbox();
    push_server_inbox();
    if (client_inbox.size() != client_before || server_inbox.size() != server_before) progress = true;
    if (!progress && !client_write_wait.pending && !server_write_wait.pending) return;
  }
}

template <typename Sink>
static void expect_error(Sink& sink, client::config::error_type expect, char const* msg) {
  try {
    sink.await_resume();
    check(false, msg);
  } catch (client::config::error_type err) {
    check(err == expect, msg);
  }
}

static LoopTask run_loopback() {
  {
    client::outbound::outbound_api unbound;
    auto result = unbound.builtins().empty();
    if (!result.await_ready()) {
      check(false, "api_not_bound ready");
    }
    expect_error(result, client::config::make_error_api_not_bound(), "api_not_bound");
  }

  client::outbound::outbound_api client_calls;
  client_handlers client_impl;
  client::inbound::inbound_api_native<client_handlers> client_in(client_impl);
  client::codec::codec client_codec;
  client::connector::connector client_connector(client_write, client_calls, client_in, client_codec);
  client_conn = &client_connector;

  server::outbound::outbound_api server_calls;
  server_handlers server_impl;
  server::inbound::inbound_api_native<server_handlers> server_in(server_impl);
  server::codec::codec server_codec;
  server::connector::connector server_connector(server_write, server_calls, server_in, server_codec);
  server_conn = &server_connector;

  {
    auto first = client_calls.builtins().empty();
    auto second = client_calls.builtins().get_u16();
    if (!second.await_ready()) {
      check(false, "buffer_busy ready");
    }
    expect_error(second, client::config::make_error_buffer_busy(), "buffer_busy");
    co_await first;
    co_await YieldToPump{};
    check(true, "empty");
  }

  {
    auto result = client_calls.builtins().get_u16();
    check(co_await result == 42, "get_u16");
    co_await YieldToPump{};
  }

  {
    auto result = client_calls.builtins().set_u16(77);
    co_await result;
    co_await YieldToPump{};
    check(server_impl.builtins_storage.last_u16 == 77, "set_u16");
  }

  {
    auto result = client_calls.builtins().set_u16_reply(55);
    co_await result;
    co_await YieldToPump{};
    check(server_impl.builtins_storage.last_u16 == 55, "set_u16_reply");
  }

  {
    auto result = client_calls.builtins().echo_u16(9);
    check(co_await result == 9, "echo_u16");
    co_await YieldToPump{};
  }

  {
    auto result = client_calls.builtins().get_string();
    check(co_await result == "hello", "get_string");
    co_await YieldToPump{};
  }

  {
    auto result = client_calls.builtins().echo_string("wire");
    check(co_await result == "wire", "echo_string");
    co_await YieldToPump{};
  }

  {
    auto result = client_calls.user_defined().get_struct();
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.text == "tok" && value.number == 99, "get_struct");
  }

  {
    auto result = client_calls.user_defined().echo_struct(client::types::struct_type{"echo", 4});
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.text == "echo" && value.number == 4, "echo_struct");
  }

  {
    auto result = client_calls.user_defined().get_alternative();
    check(client::config::alternative_index(co_await result) == 0, "get_alternative");
    co_await YieldToPump{};
  }

  {
    auto result = client_calls.user_defined().echo_alternative(client::types::builtin_string{"alt"});
    auto value = co_await result;
    co_await YieldToPump{};
    check(client::config::alternative_index(value) == 1 && client::config::alternative_value<1>(value) == "alt", "echo_alternative");
  }

  {
    auto result = client_calls.user_defined().get_list();
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.size() == 2 && value[0] == "a" && value[1] == "b", "get_list");
  }

  {
    auto result = client_calls.user_defined().echo_list({"x", "y"});
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.size() == 2 && value[0] == "x" && value[1] == "y", "echo_list");
  }

  {
    auto result = client_calls.builtins().get_bytes();
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.size() == 3 && value.data()[0] == 1 && value.data()[1] == 2 && value.data()[2] == 3, "get_bytes");
  }

  {
    auto result = client_calls.builtins().echo_bytes({9, 8});
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.size() == 2 && value.data()[0] == 9 && value.data()[1] == 8, "echo_bytes");
  }

  {
    auto result = client_calls.user_defined().get_enum();
    check(co_await result == client::types::enum_type::alpha, "get_enum");
    co_await YieldToPump{};
  }

  {
    auto result = client_calls.user_defined().echo_enum(client::types::enum_type::beta);
    check(co_await result == client::types::enum_type::beta, "echo_enum");
    co_await YieldToPump{};
  }

  {
    auto result = client_calls.user_defined().get_map();
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.size() == 1 && value.at("k") == 7, "get_map");
  }

  {
    auto result = client_calls.user_defined().echo_map({{"m", 4}});
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.size() == 1 && value.at("m") == 4, "echo_map");
  }

  {
    auto result = client_calls.user_defined().get_set();
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.size() == 2 && value.contains("a") && value.contains("b"), "get_set");
  }

  {
    auto result = client_calls.user_defined().echo_set({"x", "y"});
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.size() == 2 && value.contains("x") && value.contains("y"), "echo_set");
  }

  {
    auto result = client_calls.user_defined().get_list_struct();
    auto value = co_await result;
    co_await YieldToPump{};
    check(value.size() == 1 && value[0].text == "t" && value[0].number == 3, "get_list_struct");
  }

  {
    auto result = server_calls.builtins().get_u16();
    check(co_await result == 7, "server get_u16");
    co_await YieldToPump{};
  }

  {
    auto result = server_calls.builtins().empty();
    co_await result;
    co_await YieldToPump{};
    check(true, "server empty");
  }

  {
    auto client_result = client_calls.builtins().get_u16();
    auto server_result = server_calls.builtins().get_u16();
    auto client_value = co_await client_result;
    auto server_value = co_await server_result;
    co_await YieldToPump{};
    check(client_value == 42 && server_value == 7, "concurrent get_u16");
  }
}

int main() {
  auto task = run_loopback();
  for (int i = 0; i < 10000 && !task.done(); ++i) {
    if (pump_waiter) {
      auto handle = std::exchange(pump_waiter, {});
      handle.resume();
      continue;
    }
    resume_transport();
  }
  for (int i = 0; i < 32; ++i) resume_transport();
  if (!task.done()) {
    std::cerr << "FAIL loopback did not finish\n";
    return 1;
  }
  if (fails != 0) {
    std::cerr << fails << " failures\n";
    return 1;
  }
  return 0;
}
