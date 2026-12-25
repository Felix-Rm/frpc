#pragma once

namespace ${namespace} {

template <typename Calls, typename Handlers, typename Codec>
${classname}::${classname}(${typ::write_fn_type} write, Calls& calls, Handlers& handlers, Codec const& codec)
    : ${mem::write}(${cfg::fn::move}(write)),
      ${mem::buffer}(),
      ${mem::frame}(${mem::buffer}.view(0, 0)),
      ${mem::on_outbound_package}(${cfg::fn::make_function}(calls, &Calls::${pfx::fn::on_package})),
      ${mem::on_inbound_package}(${cfg::fn::make_function}(handlers, &Handlers::${pfx::fn::on_package})),
      ${mem::flush_replies}(${cfg::fn::make_function}(handlers, &Handlers::${pfx::fn::flush_replies})) {
  (void)codec;
  calls.${pfx::fn::attach}(this);
  handlers.${pfx::fn::attach}(this);
}

}  // namespace ${namespace}
