#include "frpc_connector.hpp"

namespace ${namespace} {

${cfg::cls::message_buffer_type}* ${classname}::${fn::prepare_message_buffer}() {
  if (${mem::transmit_state} != ${typ::state}::${enm::idle}) return nullptr;
  ${fn::release_buffer}();
  return &${mem::buffer};
}

void ${classname}::${fn::release_message_buffer}() {
  if (${mem::transmit_state} != ${typ::state}::${enm::receiving}) return;
  ${fn::release_buffer}();
}

void ${classname}::${fn::hold_inbound}() {
  if (${mem::transmit_state} != ${typ::state}::${enm::idle}) return;
  ${mem::transmit_state} = ${typ::state}::${enm::handling};
}

void ${classname}::${fn::release_inbound}() {
  if (${mem::transmit_state} != ${typ::state}::${enm::handling}) return;
  ${mem::transmit_state} = ${typ::state}::${enm::idle};
  if (${mem::flush_replies}) ${mem::flush_replies}();
}

${cfg::cls::error_type} ${classname}::${fn::flush_message_buffer}(${cfg::cls::message_buffer_type::view_type} remaining) {
  if (remaining.data() < ${mem::buffer}.data() || remaining.data() > ${mem::buffer}.data() + ${mem::buffer}.size()) {
    if (${mem::transmit_state} == ${typ::state}::${enm::call}) ${fn::complete_send_call}(${cfg::fn::make_error_internal_error}());
    ${fn::release_buffer}();
    return ${cfg::fn::make_error_internal_error}();
  }
  ${cfg::typ::size_type} size = static_cast<${cfg::typ::size_type}>(remaining.data() - ${mem::buffer}.data());
  if (!${mem::buffer}.resize(size)) {
    if (${mem::transmit_state} == ${typ::state}::${enm::call}) ${fn::complete_send_call}(${cfg::fn::make_error_internal_error}());
    ${fn::release_buffer}();
    return ${cfg::fn::make_error_internal_error}();
  }
  ${mem::frame} = ${mem::buffer}.view(0, size);
  if (${mem::transmit_state} != ${typ::state}::${enm::call}) ${mem::transmit_state} = ${typ::state}::${enm::reply};
  ${fn::start_write}();
  return ${cfg::fn::make_error_ok}();
}

void ${classname}::${fn::flush_message_buffer}(${cfg::cls::message_buffer_type::view_type} remaining, ${cfg::cls::result_source_handle} source, ${cfg::typ::u16_type} correlation, ${cfg::typ::u32_type} timeout_ms) {
  if (${mem::transmit_state} == ${typ::state}::${enm::call} || ${mem::transmit_state} == ${typ::state}::${enm::call_write}) {
    source.${fn::set_error}(${cfg::fn::make_error_buffer_busy}());
    return;
  }
  ${cfg::typ::u32_type} started_ms = ${cfg::fn::now_ms}();
  if (correlation != 0) {
    ${cfg::cls::active_call_buffer_type::element_type} element;
    element.${mem::correlation} = correlation;
    element.${mem::timeout_ms} = timeout_ms;
    element.${mem::started_ms} = started_ms;
    if (!${mem::active_calls}.insert(${cfg::fn::move}(element)) || ${fn::get_pending_message}(correlation) == nullptr) {
      source.${fn::set_error}(${cfg::fn::make_error_no_pending_message_slot}());
      ${fn::release_buffer}();
      return;
    }
  }
  ${mem::send_slot}.${mem::correlation} = correlation;
  ${mem::send_slot}.${mem::timeout_ms} = timeout_ms;
  ${mem::send_slot}.${mem::started_ms} = started_ms;
  ${mem::send_slot}.${mem::source} = ${cfg::fn::move}(source);
  ${mem::transmit_state} = ${typ::state}::${enm::call};
  ${fn::flush_message_buffer}(remaining);
}

void ${classname}::${fn::release_buffer}() {
  ${mem::buffer}.clear();
  ${mem::frame} = ${mem::buffer}.view(0, 0);
  ${mem::transmit_state} = ${typ::state}::${enm::idle};
}

${cfg::typ::bool_type} ${classname}::${fn::decode_frame_size}(${cfg::cls::message_buffer_type::const_view_type}& in, ${cfg::typ::size_type}& value, ${cfg::typ::size_type}& width) const {
  value = 0;
  width = 0;
  for (${cfg::typ::u8_type} shift = 0; shift < sizeof(${cfg::typ::size_type}) * 8; shift += 7) {
    if (in.size() < 1) return false;
    ${cfg::typ::u8_type} byte = in[0];
    in = in.subview(1);
    value |= static_cast<${cfg::typ::size_type}>(byte & 0x7fu) << shift;
    ++width;
    if ((byte & 0x80u) == 0) return true;
  }
  return false;
}

${cfg::typ::size_type} ${classname}::${fn::receive_target}() {
  if (${mem::frame}.empty()) return 1;
  ${cfg::cls::message_buffer_type::const_view_type} probe = ${mem::frame};
  ${cfg::typ::size_type} body_len = 0;
  ${cfg::typ::size_type} size_width = 0;
  if (!${fn::decode_frame_size}(probe, body_len, size_width)) {
    if (${mem::frame}.size() >= sizeof(${cfg::typ::size_type}) * 8 / 7 + 1) return 0;
    return ${mem::frame}.size() + 1;
  }
  ${cfg::typ::size_type} total = size_width + body_len;
  if (total < ${mem::frame}.size()) return 0;
  if (!${mem::buffer}.resize(total)) return 0;
  ${mem::frame} = ${mem::buffer}.view(0, ${mem::frame}.size());
  return total;
}

${cfg::typ::size_type} ${classname}::${fn::receive_data}(${cfg::cls::message_buffer_type::const_view_type} const& data) {
  ${fn::expire_pending}();
  if (${mem::transmit_state} != ${typ::state}::${enm::idle} && ${mem::transmit_state} != ${typ::state}::${enm::receiving}) return 0;
  ${cfg::typ::size_type} consumed = 0;
  while (consumed < data.size() && (${mem::transmit_state} == ${typ::state}::${enm::idle} || ${mem::transmit_state} == ${typ::state}::${enm::receiving})) {
    ${cfg::typ::size_type} target = ${fn::receive_target}();
    if (target == 0) {
      ${fn::release_buffer}();
      break;
    }
    if (${mem::frame}.size() >= target) {
      ${fn::decode_incoming}();
      continue;
    }
    ${cfg::typ::size_type} filled = ${mem::frame}.size();
    ${cfg::typ::size_type} take = target - filled;
    if (take > data.size() - consumed) take = data.size() - consumed;
    if (!${mem::buffer}.resize(filled + take)) {
      ${fn::release_buffer}();
      break;
    }
    ${cfg::fn::copy_bytes}(${mem::buffer}.data() + filled, data.data() + consumed, take);
    ${mem::frame} = ${mem::buffer}.view(0, filled + take);
    ${mem::transmit_state} = ${typ::state}::${enm::receiving};
    consumed += take;
    if (${mem::frame}.size() >= target) ${fn::decode_incoming}();
  }
  return consumed;
}

void ${classname}::${fn::start_write}() {
  if (!${mem::write} || (${mem::transmit_state} != ${typ::state}::${enm::call} && ${mem::transmit_state} != ${typ::state}::${enm::reply})) return;
  if (${mem::frame}.empty()) {
    ${fn::complete_send_call}(${cfg::fn::make_error_ok}());
    ${fn::release_buffer}();
    if (${mem::flush_replies}) ${mem::flush_replies}();
    return;
  }
  ${mem::transmit_state} = ${mem::transmit_state} == ${typ::state}::${enm::call} ? ${typ::state}::${enm::call_write} : ${typ::state}::${enm::reply_write};
  ${mem::write_result} = ${cfg::fn::native_async_to_result}<${cfg::typ::size_type}>(${mem::write}(${mem::frame}));
  ${mem::write_result}.${fn::on_error}(${cfg::fn::make_function}(*this, &${classname}::${fn::on_write_error}));
  ${mem::write_result}.${fn::on_result}(${cfg::fn::make_function}(*this, &${classname}::${fn::on_write_result}));
}

void ${classname}::${fn::on_write_error}(${cfg::cls::error_type} err) {
  ${fn::finish_write}(err, 0);
}

void ${classname}::${fn::on_write_result}(${cfg::typ::size_type} const& n) {
  if (n == 0) {
    ${mem::transmit_state} = ${mem::transmit_state} == ${typ::state}::${enm::call_write} ? ${typ::state}::${enm::call} : ${typ::state}::${enm::reply};
    ${fn::start_write}();
    return;
  }
  ${fn::finish_write}(${cfg::fn::make_error_ok}(), n);
}

void ${classname}::${fn::complete_send_call}(${cfg::cls::error_type} err) {
  if (${mem::transmit_state} != ${typ::state}::${enm::call}) return;
  ${mem::transmit_state} = ${typ::state}::${enm::reply};
  ${cfg::typ::u16_type} correlation = ${mem::send_slot}.${mem::correlation};
  ${mem::send_slot}.${mem::correlation} = 0;
  ${cfg::cls::active_call_buffer_type::element_type}* slot = correlation == 0 ? nullptr : ${fn::get_pending_message}(correlation);
  if (correlation == 0 || slot != nullptr) {
    if (err != ${cfg::fn::make_error_ok}()) ${mem::send_slot}.${mem::source}.${fn::set_error}(err);
    else if (correlation == 0) ${mem::send_slot}.${mem::source}.${fn::set_value}();
  }
  if (correlation != 0 && err == ${cfg::fn::make_error_ok}() && slot != nullptr) {
    slot->${mem::source} = ${cfg::fn::move}(${mem::send_slot}.${mem::source});
    return;
  }
  if (slot != nullptr) ${fn::finalize_pending_message}(*slot);
  ${mem::send_slot}.${mem::source} = ${cfg::cls::result_source_handle}{};
}

void ${classname}::${fn::finish_write}(${cfg::cls::error_type} err, ${cfg::typ::size_type} n) {
  if (${mem::transmit_state} != ${typ::state}::${enm::call_write} && ${mem::transmit_state} != ${typ::state}::${enm::reply_write}) return;
  ${mem::transmit_state} = ${mem::transmit_state} == ${typ::state}::${enm::call_write} ? ${typ::state}::${enm::call} : ${typ::state}::${enm::reply};
  if (err != ${cfg::fn::make_error_ok}()) {
    ${fn::complete_send_call}(err);
    ${fn::release_buffer}();
    if (${mem::flush_replies}) ${mem::flush_replies}();
    return;
  }
  if (n > ${mem::frame}.size()) n = ${mem::frame}.size();
  ${mem::frame} = ${mem::frame}.subview(n);
  if (!${mem::frame}.empty()) {
    ${fn::start_write}();
    return;
  }
  ${fn::complete_send_call}(${cfg::fn::make_error_ok}());
  ${fn::release_buffer}();
  if (${mem::flush_replies}) ${mem::flush_replies}();
}

void ${classname}::${fn::decode_incoming}() {
  if ((${mem::transmit_state} != ${typ::state}::${enm::idle} && ${mem::transmit_state} != ${typ::state}::${enm::receiving}) || ${mem::frame}.empty()) return;
  ${cfg::typ::size_type} target = ${fn::receive_target}();
  if (target == 0) {
    ${fn::release_buffer}();
    return;
  }
  if (${mem::frame}.size() < target) return;
  ${cfg::cls::message_buffer_type::const_view_type} view = ${mem::frame};
  ${cfg::cls::message_buffer_type::const_view_type} probe = view;
  ${cfg::typ::size_type} body_len = 0;
  ${cfg::typ::size_type} size_width = 0;
  if (!${fn::decode_frame_size}(probe, body_len, size_width)) {
    ${fn::release_buffer}();
    return;
  }
  ${cfg::cls::message_buffer_type::const_view_type} remaining = view.subview(size_width, body_len);
  ${cfg::cls::error_type} err = ${cfg::fn::make_error_invalid_call_id}();
  if (${mem::on_outbound_package}) {
    remaining = view.subview(size_width, body_len);
    err = ${mem::on_outbound_package}(remaining);
  }
  if (err != ${cfg::fn::make_error_ok}() && ${mem::on_inbound_package}) {
    remaining = view.subview(size_width, body_len);
    err = ${mem::on_inbound_package}(remaining);
  }
  (void)err;
  if (${mem::transmit_state} == ${typ::state}::${enm::receiving}) ${fn::release_buffer}();
  if (${mem::transmit_state} == ${typ::state}::${enm::idle} && ${mem::flush_replies}) ${mem::flush_replies}();
}

void ${classname}::${fn::expire_pending}() {
  ${cfg::typ::u32_type} now = ${cfg::fn::now_ms}();
  for (auto it = ${mem::active_calls}.begin(); it != ${mem::active_calls}.end(); ++it) {
    auto& element = it.value();
    if (element.${mem::correlation} == 0) continue;
    if ((${mem::transmit_state} == ${typ::state}::${enm::call} || ${mem::transmit_state} == ${typ::state}::${enm::call_write}) && element.${mem::correlation} == ${mem::send_slot}.${mem::correlation}) continue;
    if (element.${mem::timeout_ms} != 0 && now - element.${mem::started_ms} >= element.${mem::timeout_ms}) {
      element.${mem::source}.${fn::set_error}(${cfg::fn::make_error_response_timeout}());
      element.${mem::correlation} = 0;
    }
  }
}

${cfg::typ::u16_type} ${classname}::${fn::create_correlation}() {
  for (;;) {
    ${mem::correlation_state} = static_cast<${cfg::typ::u16_type}>(${mem::correlation_state} + 0x9e37u);
    ${cfg::typ::u16_type} candidate = ${mem::correlation_state};
    candidate = static_cast<${cfg::typ::u16_type}>(candidate ^ (candidate >> 7));
    candidate = static_cast<${cfg::typ::u16_type}>(candidate * 0x9e37u);
    candidate = static_cast<${cfg::typ::u16_type}>(candidate ^ (candidate >> 9));
    candidate = static_cast<${cfg::typ::u16_type}>(candidate * 0x85ebu);
    candidate = static_cast<${cfg::typ::u16_type}>(candidate ^ (candidate >> 8));
    candidate = static_cast<${cfg::typ::u16_type}>((candidate & 0xfffeu) | ${correlation_parity}u);
    if (candidate == 0) continue;
    if (${fn::get_pending_message}(candidate) == nullptr) return candidate;
  }
}

${cfg::cls::active_call_buffer_type::element_type}* ${classname}::${fn::get_pending_message}(${cfg::typ::u16_type} correlation) {
  if (correlation == 0 || (correlation & 1u) != ${correlation_parity}u) return nullptr;
  for (auto it = ${mem::active_calls}.begin(); it != ${mem::active_calls}.end(); ++it) {
    if (it.value().${mem::correlation} == correlation) return &it.value();
  }
  return nullptr;
}

void ${classname}::${fn::finalize_pending_message}(${cfg::cls::active_call_buffer_type::element_type}& element) {
  element.${mem::correlation} = 0;
}

}  // namespace ${namespace}
