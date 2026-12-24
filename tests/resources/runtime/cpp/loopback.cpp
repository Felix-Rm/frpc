#include "client_codec.hpp"
#include "client_connector.hpp"
#include "client_handlers.hpp"
#include "client_outbound_api.hpp"
#include "server_codec.hpp"
#include "server_connector.hpp"
#include "server_handlers.hpp"
#include "server_outbound_api.hpp"

#include <cstdint>
#include <iostream>
#include <vector>

static client::connector::connector* client_conn = nullptr;
static server::connector::connector* server_conn = nullptr;
static int fails = 0;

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

struct DoneWait {
  bool* done;
  void operator()() { *done = true; }
};

struct ErrorWait {
  bool* flag;
  client::config::error_type expect;
  void operator()(client::config::error_type err) { *flag = err == expect; }
};

struct EmptyError {
  void operator()(client::config::error_type err) { std::cerr << "empty error " << static_cast<int>(err) << "\n"; }
};

template <typename T>
struct EqualWait {
  bool* done;
  T expect;
  void operator()(T const& value) { *done = value == expect; }
};

struct StructWait {
  bool* done;
  char const* text;
  client::types::builtin_i64 number;
  void operator()(client::types::struct_type const& value) { *done = value.text == text && value.number == number; }
};

struct AlternativeWait {
  bool* done;
  client::config::size_type index;
  void operator()(client::types::alternative const& value) { *done = value.index() == index; }
};

struct AlternativeTextWait {
  bool* done;
  void operator()(client::types::alternative const& value) { *done = value.index() == 1 && value.template value<1>() == "alt"; }
};

struct ListWait {
  bool* done;
  char const* first;
  char const* second;
  void operator()(client::config::list_type<client::types::builtin_string> const& value) {
    auto it = value.begin();
    *done = value.size() == 2 && it.value() == first && (++it).value() == second;
  }
};

struct BytesWait {
  bool* done;
  client::types::builtin_u8 a;
  client::types::builtin_u8 b;
  client::types::builtin_u8 c;
  client::config::size_type size;
  void operator()(client::types::builtin_bytes const& value) {
    *done = value.size() == size && value.data()[0] == a && value.data()[1] == b && (size < 3 || value.data()[2] == c);
  }
};

struct MapWait {
  bool* done;
  char const* key;
  client::types::builtin_i32 value;
  void operator()(client::config::map_type<client::types::builtin_string, client::types::builtin_i32> const& value) {
    auto it = value.begin();
    *done = value.size() == 1 && it.key() == key && it.value() == this->value;
  }
};

struct ListStructWait {
  bool* done;
  void operator()(client::config::list_type<client::types::struct_type> const& value) {
    auto it = value.begin();
    *done = value.size() == 1 && it.value().text == "t" && it.value().number == 3;
  }
};

static void check(bool ok, char const* msg) {
  if (!ok) {
    std::cerr << "FAIL " << msg << "\n";
    ++fails;
  }
}

static void resume_transport();

static bool drive(bool& done) {
  for (int i = 0; i < 10000 && !done; ++i) resume_transport();
  for (int i = 0; i < 32; ++i) resume_transport();
  return done;
}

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

static client::config::result_sink_type<client::config::size_type> client_write(client::config::message_buffer_type::const_view_type span) {
  auto parts = client::config::make_result<client::config::size_type>();
  server_inbox.insert(server_inbox.end(), span.data(), span.data() + span.size());
  client_write_wait.pending = true;
  client_write_wait.size = span.size();
  client_write_wait.source = client::config::move(parts.source);
  return client::config::move(parts.sink);
}

static server::config::result_sink_type<server::config::size_type> server_write(server::config::message_buffer_type::const_view_type span) {
  auto parts = server::config::make_result<server::config::size_type>();
  client_inbox.insert(client_inbox.end(), span.data(), span.data() + span.size());
  server_write_wait.pending = true;
  server_write_wait.size = span.size();
  server_write_wait.source = server::config::move(parts.source);
  return server::config::move(parts.sink);
}

static void resume_transport() {
  if (client_write_wait.pending) {
    client_write_wait.pending = false;
    client_write_wait.source.set_value(client_write_wait.size);
    push_server_inbox();
  }
  if (server_write_wait.pending) {
    server_write_wait.pending = false;
    server_write_wait.source.set_value(server_write_wait.size);
    push_client_inbox();
  }
  push_client_inbox();
  push_server_inbox();
}

int main() {
  {
    client::outbound::outbound_api unbound;
    bool unbound_err = false;
    auto result = unbound.builtins().empty();
    ErrorWait unbound_wait{&unbound_err, client::config::make_error_api_not_bound()};
    result.on_error({&unbound_wait, &ErrorWait::operator()});
    check(unbound_err, "api_not_bound");
  }

  client::outbound::outbound_api client_calls;
  client_handlers client_in;
  client::codec::codec client_codec;
  client::connector::connector client_connector(client_write, client_calls, client_in, client_codec);
  client_conn = &client_connector;

  server::outbound::outbound_api server_calls;
  server_handlers server_in;
  server::codec::codec server_codec;
  server::connector::connector server_connector(server_write, server_calls, server_in, server_codec);
  server_conn = &server_connector;

  {
    auto first = client_calls.builtins().empty();
    auto second = client_calls.builtins().get_u16();
    bool busy = false;
    ErrorWait busy_wait{&busy, client::config::make_error_buffer_busy()};
    second.on_error({&busy_wait, &ErrorWait::operator()});
    check(busy, "buffer_busy");
    bool done = false;
    DoneWait done_wait{&done};
    EmptyError empty_error;
    first.on_result({&done_wait, &DoneWait::operator()});
    first.on_error({&empty_error, &EmptyError::operator()});
    check(drive(done), "empty drive");
    check(done, "empty");
  }

  {
    auto result = client_calls.builtins().get_u16();
    bool done = false;
    EqualWait<client::types::builtin_u16> wait{&done, 42};
    result.on_result({&wait, &EqualWait<client::types::builtin_u16>::operator()});
    check(drive(done), "get_u16 drive");
    check(done, "get_u16");
  }

  {
    auto result = client_calls.builtins().set_u16(77);
    bool done = false;
    DoneWait wait{&done};
    result.on_result({&wait, &DoneWait::operator()});
    check(drive(done), "set_u16 drive");
    check(done && server_in.builtins_storage.last_u16 == 77, "set_u16");
  }

  {
    auto result = client_calls.builtins().set_u16_reply(55);
    bool done = false;
    DoneWait wait{&done};
    result.on_result({&wait, &DoneWait::operator()});
    check(drive(done), "set_u16_reply drive");
    check(done && server_in.builtins_storage.last_u16 == 55, "set_u16_reply");
  }

  {
    auto result = client_calls.builtins().echo_u16(9);
    bool done = false;
    EqualWait<client::types::builtin_u16> wait{&done, 9};
    result.on_result({&wait, &EqualWait<client::types::builtin_u16>::operator()});
    check(drive(done), "echo_u16 drive");
    check(done, "echo_u16");
  }

  {
    auto result = client_calls.builtins().get_string();
    bool done = false;
    EqualWait<client::types::builtin_string> wait{&done, "hello"};
    result.on_result({&wait, &EqualWait<client::types::builtin_string>::operator()});
    check(drive(done), "get_string drive");
    check(done, "get_string");
  }

  {
    auto result = client_calls.builtins().echo_string("wire");
    bool done = false;
    EqualWait<client::types::builtin_string> wait{&done, "wire"};
    result.on_result({&wait, &EqualWait<client::types::builtin_string>::operator()});
    check(drive(done), "echo_string drive");
    check(done, "echo_string");
  }

  {
    auto result = client_calls.user_defined().get_struct();
    bool done = false;
    StructWait wait{&done, "tok", 99};
    result.on_result({&wait, &StructWait::operator()});
    check(drive(done), "get_struct drive");
    check(done, "get_struct");
  }

  {
    auto result = client_calls.user_defined().echo_struct(client::types::struct_type{"echo", 4});
    bool done = false;
    StructWait wait{&done, "echo", 4};
    result.on_result({&wait, &StructWait::operator()});
    check(drive(done), "echo_struct drive");
    check(done, "echo_struct");
  }

  {
    auto result = client_calls.user_defined().get_alternative();
    bool done = false;
    AlternativeWait wait{&done, 0};
    result.on_result({&wait, &AlternativeWait::operator()});
    check(drive(done), "get_alternative drive");
    check(done, "get_alternative");
  }

  {
    auto result = client_calls.user_defined().echo_alternative(client::types::builtin_string{"alt"});
    bool done = false;
    AlternativeTextWait wait{&done};
    result.on_result({&wait, &AlternativeTextWait::operator()});
    check(drive(done), "echo_alternative drive");
    check(done, "echo_alternative");
  }

  {
    auto result = client_calls.user_defined().get_list();
    bool done = false;
    ListWait wait{&done, "a", "b"};
    result.on_result({&wait, &ListWait::operator()});
    check(drive(done), "get_list drive");
    check(done, "get_list");
  }

  {
    auto result = client_calls.user_defined().echo_list({"x", "y"});
    bool done = false;
    ListWait wait{&done, "x", "y"};
    result.on_result({&wait, &ListWait::operator()});
    check(drive(done), "echo_list drive");
    check(done, "echo_list");
  }

  {
    auto result = client_calls.builtins().get_bytes();
    bool done = false;
    BytesWait wait{&done, 1, 2, 3, 3};
    result.on_result({&wait, &BytesWait::operator()});
    check(drive(done), "get_bytes drive");
    check(done, "get_bytes");
  }

  {
    auto result = client_calls.builtins().echo_bytes({9, 8});
    bool done = false;
    BytesWait wait{&done, 9, 8, 0, 2};
    result.on_result({&wait, &BytesWait::operator()});
    check(drive(done), "echo_bytes drive");
    check(done, "echo_bytes");
  }

  {
    auto result = client_calls.user_defined().get_enum();
    bool done = false;
    EqualWait<client::types::enum_type> wait{&done, client::types::enum_type::alpha};
    result.on_result({&wait, &EqualWait<client::types::enum_type>::operator()});
    check(drive(done), "get_enum drive");
    check(done, "get_enum");
  }

  {
    auto result = client_calls.user_defined().echo_enum(client::types::enum_type::beta);
    bool done = false;
    EqualWait<client::types::enum_type> wait{&done, client::types::enum_type::beta};
    result.on_result({&wait, &EqualWait<client::types::enum_type>::operator()});
    check(drive(done), "echo_enum drive");
    check(done, "echo_enum");
  }

  {
    auto result = client_calls.user_defined().get_map();
    bool done = false;
    MapWait wait{&done, "k", 7};
    result.on_result({&wait, &MapWait::operator()});
    check(drive(done), "get_map drive");
    check(done, "get_map");
  }

  {
    auto result = client_calls.user_defined().echo_map({{"m", 4}});
    bool done = false;
    MapWait wait{&done, "m", 4};
    result.on_result({&wait, &MapWait::operator()});
    check(drive(done), "echo_map drive");
    check(done, "echo_map");
  }

  {
    auto result = client_calls.user_defined().get_list_struct();
    bool done = false;
    ListStructWait wait{&done};
    result.on_result({&wait, &ListStructWait::operator()});
    check(drive(done), "get_list_struct drive");
    check(done, "get_list_struct");
  }

  {
    auto result = server_calls.builtins().get_u16();
    bool done = false;
    EqualWait<server::types::builtin_u16> wait{&done, 7};
    result.on_result({&wait, &EqualWait<server::types::builtin_u16>::operator()});
    check(drive(done), "server get_u16 drive");
    check(done, "server get_u16");
  }

  {
    auto result = server_calls.builtins().empty();
    bool done = false;
    DoneWait wait{&done};
    result.on_result({&wait, &DoneWait::operator()});
    check(drive(done), "server empty drive");
    check(done, "server empty");
  }

  if (fails != 0) {
    std::cerr << fails << " failures\n";
    return 1;
  }
  return 0;
}
