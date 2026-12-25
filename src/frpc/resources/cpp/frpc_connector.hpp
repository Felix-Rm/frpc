#pragma once

#include "frpc_config.hpp"

namespace ${namespace} {

enum class ${typ::state} : ${cfg::typ::u8_type} {
  ${enm::idle},
  ${enm::receiving},
  ${enm::call},
  ${enm::call_write},
  ${enm::reply},
  ${enm::reply_write},
  ${enm::handling},
};

class ${classname} {
 public:
  using ${typ::write_result_type} = decltype(${cfg::fn::result_to_native_async}(std::declval<${cfg::cls::result_sink_type}<${cfg::typ::size_type}>>()));
  using ${typ::write_fn_type} = ${cfg::typ::function_type}<${typ::write_result_type}(${cfg::cls::message_buffer_type::const_view_type})>;
  using ${typ::on_package_fn_type} = ${cfg::typ::function_type}<${cfg::cls::error_type}(${cfg::cls::message_buffer_type::const_view_type}&)>;
  using ${typ::flush_fn_type} = ${cfg::typ::function_type}<void()>;

  template <typename Calls, typename Handlers, typename Codec>
  ${classname}(${typ::write_fn_type} write, Calls& calls, Handlers& handlers, Codec const& codec);

  ${cfg::cls::message_buffer_type}* ${fn::prepare_message_buffer}();
  void ${fn::release_message_buffer}();
  void ${fn::hold_inbound}();
  void ${fn::release_inbound}();
  ${cfg::cls::error_type} ${fn::flush_message_buffer}(${cfg::cls::message_buffer_type::view_type} remaining);
  void ${fn::flush_message_buffer}(${cfg::cls::message_buffer_type::view_type} remaining, ${cfg::cls::result_source_handle} source, ${cfg::typ::u16_type} correlation, ${cfg::typ::u32_type} timeout_ms);
  ${cfg::typ::size_type} ${fn::receive_data}(${cfg::cls::message_buffer_type::const_view_type} const& data);

  ${cfg::typ::u16_type} ${fn::create_correlation}();
  ${cfg::cls::active_call_buffer_type::element_type}* ${fn::get_pending_message}(${cfg::typ::u16_type} correlation);
  void ${fn::finalize_pending_message}(${cfg::cls::active_call_buffer_type::element_type}& element);

 private:
  ${cfg::typ::bool_type} ${fn::decode_frame_size}(${cfg::cls::message_buffer_type::const_view_type}& in, ${cfg::typ::size_type}& value, ${cfg::typ::size_type}& width) const;
  ${cfg::typ::size_type} ${fn::receive_target}();
  void ${fn::release_buffer}();
  void ${fn::start_write}();
  void ${fn::on_write_error}(${cfg::cls::error_type} err);
  void ${fn::on_write_result}(${cfg::typ::size_type} const& n);
  void ${fn::finish_write}(${cfg::cls::error_type} err, ${cfg::typ::size_type} n);
  void ${fn::decode_incoming}();
  void ${fn::expire_pending}();
  void ${fn::complete_send_call}(${cfg::cls::error_type} err);

  ${typ::write_fn_type} ${mem::write};
  ${cfg::cls::message_buffer_type} ${mem::buffer};
  ${cfg::cls::message_buffer_type::view_type} ${mem::frame};
  ${cfg::cls::active_call_buffer_type} ${mem::active_calls};
  ${cfg::cls::active_call_buffer_type::element_type} ${mem::send_slot}{};
  ${typ::state} ${mem::transmit_state}{${typ::state}::${enm::idle}};
  ${cfg::cls::result_sink_type}<${cfg::typ::size_type}> ${mem::write_result};
  ${cfg::typ::u16_type} ${mem::correlation_state}{0x9e37};
  ${typ::on_package_fn_type} ${mem::on_outbound_package};
  ${typ::on_package_fn_type} ${mem::on_inbound_package};
  ${typ::flush_fn_type} ${mem::flush_replies};
};

}  // namespace ${namespace}

#include "frpc_connector.ipp"

