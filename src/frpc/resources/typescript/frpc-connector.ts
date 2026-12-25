import { ${cls::active_call_buffer_type}, ${cls::error_type}, ${fn::make_error_buffer_busy}, ${fn::make_error_internal_error}, ${fn::make_error_invalid_call_id}, ${fn::make_error_no_pending_message_slot}, ${fn::make_error_ok}, ${fn::make_error_response_timeout}, ${cls::message_buffer_type}, ${fn::native_async_to_result}, ${fn::now_ms}, ${fn::result_to_native_async}, ${cls::result_sink_type} } from "./frpc-config.js";

type PackageFn = (buffer: ${cls::message_buffer_type}.${cls::const_view_type}) => ${cls::error_type};

enum ${typ::state} {
  ${enm::idle} = 0,
  ${enm::receiving} = 1,
  ${enm::call} = 2,
  ${enm::call_write} = 3,
  ${enm::reply} = 4,
  ${enm::reply_write} = 5,
  ${enm::handling} = 6,
}

export class ${classname} {
  private _${mem::write}: (span: ${cls::message_buffer_type}.${cls::const_view_type}) => ReturnType<typeof ${fn::result_to_native_async}<number>>;
  private _${mem::buffer} = new ${cls::message_buffer_type}();
  private _${mem::frame} = this._${mem::buffer}.view(0, 0);
  private _${mem::active_calls} = new ${cls::active_call_buffer_type}();
  private _${mem::send_slot} = new ${cls::active_call_buffer_type}.${cls::element_type}(0, null, 0, 0);
  private _${mem::transmit_state} = ${typ::state}.${enm::idle};
  private _${mem::write_result}: ${cls::result_sink_type}<number> | null = null;
  private _${mem::correlation_state} = 0x9e37;
  private _${mem::on_outbound_package}: PackageFn;
  private _${mem::on_inbound_package}: PackageFn;
  private _${mem::flush_replies}: () => void;

  constructor(write: (span: ${cls::message_buffer_type}.${cls::const_view_type}) => ReturnType<typeof ${fn::result_to_native_async}<number>>, calls: { ${pfx::fn::attach}: (c: ${classname}) => void; ${pfx::fn::on_package}: PackageFn }, handlers: { ${pfx::fn::attach}: (c: ${classname}) => void; ${pfx::fn::on_package}: PackageFn; ${pfx::fn::flush_replies}: () => void }, codec: unknown) {
    this._${mem::write} = write;
    this._${mem::on_outbound_package} = (buffer) => calls.${pfx::fn::on_package}(buffer);
    this._${mem::on_inbound_package} = (buffer) => handlers.${pfx::fn::on_package}(buffer);
    this._${mem::flush_replies} = () => handlers.${pfx::fn::flush_replies}();
    void codec;
    calls.${pfx::fn::attach}(this);
    handlers.${pfx::fn::attach}(this);
  }

  ${fn::prepare_message_buffer}(): ${cls::message_buffer_type} | null {
    if (this._${mem::transmit_state} !== ${typ::state}.${enm::idle}) return null;
    this._${fn::release_buffer}();
    return this._${mem::buffer};
  }

  ${fn::release_message_buffer}(): void {
    if (this._${mem::transmit_state} !== ${typ::state}.${enm::receiving}) return;
    this._${fn::release_buffer}();
  }

  ${fn::hold_inbound}(): void {
    if (this._${mem::transmit_state} !== ${typ::state}.${enm::idle}) return;
    this._${mem::transmit_state} = ${typ::state}.${enm::handling};
  }

  ${fn::release_inbound}(): void {
    if (this._${mem::transmit_state} !== ${typ::state}.${enm::handling}) return;
    this._${mem::transmit_state} = ${typ::state}.${enm::idle};
    this._${mem::flush_replies}();
  }

  ${fn::flush_message_buffer}(remaining: ${cls::message_buffer_type}.${cls::view_type}, source: any = null, correlation: number = 0, timeout_ms: number = 0): ${cls::error_type} | null {
    if (source !== null) {
      if (this._${mem::transmit_state} === ${typ::state}.${enm::call} || this._${mem::transmit_state} === ${typ::state}.${enm::call_write}) {
        source.${fn::set_error}(${fn::make_error_buffer_busy}());
        return null;
      }
      const started_ms = ${fn::now_ms}();
      if (correlation !== 0) {
        const element = new ${cls::active_call_buffer_type}.${cls::element_type}(correlation, null, timeout_ms, started_ms);
        if (!this._${mem::active_calls}.insert(element) || this.${fn::get_pending_message}(correlation) === null) {
          source.${fn::set_error}(${fn::make_error_no_pending_message_slot}());
          this._${fn::release_buffer}();
          return null;
        }
      }
      this._${mem::send_slot} = new ${cls::active_call_buffer_type}.${cls::element_type}(correlation, source, timeout_ms, started_ms);
      this._${mem::transmit_state} = ${typ::state}.${enm::call};
      this.${fn::flush_message_buffer}(remaining);
      return null;
    }
    const view = remaining.data();
    const storage = this._${mem::buffer}.data();
    if (view.buffer !== storage.buffer || view.byteOffset + view.byteLength !== storage.byteOffset + storage.byteLength) {
      if (this._${mem::transmit_state} === ${typ::state}.${enm::call}) this._${fn::complete_send_call}(${fn::make_error_internal_error}());
      this._${fn::release_buffer}();
      return ${fn::make_error_internal_error}();
    }
    const size = view.byteOffset - storage.byteOffset;
    if (!this._${mem::buffer}.resize(size)) {
      if (this._${mem::transmit_state} === ${typ::state}.${enm::call}) this._${fn::complete_send_call}(${fn::make_error_internal_error}());
      this._${fn::release_buffer}();
      return ${fn::make_error_internal_error}();
    }
    this._${mem::frame} = this._${mem::buffer}.view(0, size);
    if (this._${mem::transmit_state} !== ${typ::state}.${enm::call}) this._${mem::transmit_state} = ${typ::state}.${enm::reply};
    this._${fn::start_write}();
    return ${fn::make_error_ok}();
  }

  ${fn::receive_data}(data: ${cls::message_buffer_type}.${cls::const_view_type}): number {
    this._${fn::expire_pending}();
    if (this._${mem::transmit_state} !== ${typ::state}.${enm::idle} && this._${mem::transmit_state} !== ${typ::state}.${enm::receiving}) return 0;
    let consumed = 0;
    while (consumed < data.size() && (this._${mem::transmit_state} === ${typ::state}.${enm::idle} || this._${mem::transmit_state} === ${typ::state}.${enm::receiving})) {
      const target = this._${fn::receive_target}();
      if (target === 0) {
        this._${fn::release_buffer}();
        break;
      }
      if (this._${mem::frame}.size() >= target) {
        this._${fn::decode_incoming}();
        continue;
      }
      const filled = this._${mem::frame}.size();
      let take = target - filled;
      if (take > data.size() - consumed) take = data.size() - consumed;
      if (!this._${mem::buffer}.resize(filled + take)) {
        this._${fn::release_buffer}();
        break;
      }
      const dest = this._${mem::buffer}.view(filled, take);
      for (let i = 0; i < take; ++i) dest.set(i, data.get(consumed + i));
      this._${mem::frame} = this._${mem::buffer}.view(0, filled + take);
      this._${mem::transmit_state} = ${typ::state}.${enm::receiving};
      consumed += take;
      if (this._${mem::frame}.size() >= target) this._${fn::decode_incoming}();
    }
    return consumed;
  }

  private _${fn::release_buffer}(): void {
    this._${mem::buffer}.clear();
    this._${mem::frame} = this._${mem::buffer}.view(0, 0);
    this._${mem::transmit_state} = ${typ::state}.${enm::idle};
  }

  private _${fn::decode_frame_size}(view: ${cls::message_buffer_type}.${cls::const_view_type}): { ok: boolean; value: number; width: number } {
    let value = 0;
    let width = 0;
    for (let shift = 0; shift < 64; shift += 7) {
      if (view.size() < 1) return { ok: false, value: 0, width: 0 };
      const byte = view.get(0);
      view.advance(1);
      value |= (byte & 0x7f) << shift;
      width += 1;
      if ((byte & 0x80) === 0) return { ok: true, value, width };
    }
    return { ok: false, value: 0, width: 0 };
  }

  private _${fn::receive_target}(): number {
    if (this._${mem::frame}.empty()) return 1;
    const probe = this._${mem::buffer}.const_view(0, this._${mem::frame}.size());
    const decoded = this._${fn::decode_frame_size}(probe);
    if (!decoded.ok) {
      if (this._${mem::frame}.size() >= 10) return 0;
      return this._${mem::frame}.size() + 1;
    }
    const total = decoded.width + decoded.value;
    if (total < this._${mem::frame}.size()) return 0;
    if (!this._${mem::buffer}.resize(total)) return 0;
    this._${mem::frame} = this._${mem::buffer}.view(0, this._${mem::frame}.size());
    return total;
  }

  private _${fn::start_write}(): void {
    if (this._${mem::write} === null || (this._${mem::transmit_state} !== ${typ::state}.${enm::call} && this._${mem::transmit_state} !== ${typ::state}.${enm::reply})) return;
    if (this._${mem::frame}.empty()) {
      this._${fn::complete_send_call}(${fn::make_error_ok}());
      this._${fn::release_buffer}();
      this._${mem::flush_replies}();
      return;
    }
    this._${mem::transmit_state} = this._${mem::transmit_state} === ${typ::state}.${enm::call} ? ${typ::state}.${enm::call_write} : ${typ::state}.${enm::reply_write};
    this._${mem::write_result} = ${fn::native_async_to_result}<number>(this._${mem::write}(new ${cls::message_buffer_type}.${cls::const_view_type}(this._${mem::frame})));
    this._${mem::write_result}.${fn::on_error}((err) => {
      this._${fn::finish_write}(err, 0);
    });
    this._${mem::write_result}.${fn::on_result}((n) => {
      if ((n ?? 0) === 0) {
        this._${mem::transmit_state} = this._${mem::transmit_state} === ${typ::state}.${enm::call_write} ? ${typ::state}.${enm::call} : ${typ::state}.${enm::reply};
        this._${fn::start_write}();
        return;
      }
      this._${fn::finish_write}(${fn::make_error_ok}(), n ?? 0);
    });
  }

  private _${fn::complete_send_call}(err: ${cls::error_type}): void {
    if (this._${mem::transmit_state} !== ${typ::state}.${enm::call}) return;
    this._${mem::transmit_state} = ${typ::state}.${enm::reply};
    const correlation = this._${mem::send_slot}.${mem::correlation};
    this._${mem::send_slot}.${mem::correlation} = 0;
    const element = correlation === 0 ? null : this.${fn::get_pending_message}(correlation);
    if (correlation === 0 || element !== null) {
      if (err !== ${fn::make_error_ok}()) this._${mem::send_slot}.${mem::source}.${fn::set_error}(err);
      else if (correlation === 0) this._${mem::send_slot}.${mem::source}.${fn::set_value}();
    }
    if (correlation !== 0 && err === ${fn::make_error_ok}() && element !== null) {
      element.${mem::source} = this._${mem::send_slot}.${mem::source};
      this._${mem::send_slot}.${mem::source} = null;
      return;
    }
    if (element !== null) this.${fn::finalize_pending_message}(element);
    this._${mem::send_slot}.${mem::source} = null;
  }

  private _${fn::finish_write}(err: ${cls::error_type}, n: number): void {
    if (this._${mem::transmit_state} !== ${typ::state}.${enm::call_write} && this._${mem::transmit_state} !== ${typ::state}.${enm::reply_write}) return;
    this._${mem::transmit_state} = this._${mem::transmit_state} === ${typ::state}.${enm::call_write} ? ${typ::state}.${enm::call} : ${typ::state}.${enm::reply};
    if (err !== ${fn::make_error_ok}()) {
      this._${fn::complete_send_call}(err);
      this._${fn::release_buffer}();
      this._${mem::flush_replies}();
      return;
    }
    if (n > this._${mem::frame}.size()) n = this._${mem::frame}.size();
    this._${mem::frame} = this._${mem::frame}.subview(n);
    if (!this._${mem::frame}.empty()) {
      this._${fn::start_write}();
      return;
    }
    this._${fn::complete_send_call}(${fn::make_error_ok}());
    this._${fn::release_buffer}();
    this._${mem::flush_replies}();
  }

  private _${fn::decode_incoming}(): void {
    if ((this._${mem::transmit_state} !== ${typ::state}.${enm::idle} && this._${mem::transmit_state} !== ${typ::state}.${enm::receiving}) || this._${mem::frame}.empty()) return;
    const target = this._${fn::receive_target}();
    if (target === 0) {
      this._${fn::release_buffer}();
      return;
    }
    if (this._${mem::frame}.size() < target) return;
    const view = this._${mem::buffer}.const_view(0, this._${mem::frame}.size());
    const probe = view.subview(0);
    const decoded = this._${fn::decode_frame_size}(probe);
    if (!decoded.ok) {
      this._${fn::release_buffer}();
      return;
    }
    let remaining = view.subview(decoded.width, decoded.value);
    let err = ${fn::make_error_invalid_call_id}();
    remaining = view.subview(decoded.width, decoded.value);
    err = this._${mem::on_outbound_package}(remaining);
    if (err !== ${fn::make_error_ok}()) {
      remaining = view.subview(decoded.width, decoded.value);
      err = this._${mem::on_inbound_package}(remaining);
    }
    void err;
    if (this._${mem::transmit_state} === ${typ::state}.${enm::receiving}) this._${fn::release_buffer}();
    if (this._${mem::transmit_state} === ${typ::state}.${enm::idle}) this._${mem::flush_replies}();
  }

  private _${fn::expire_pending}(): void {
    const now = ${fn::now_ms}();
    for (const element of this._${mem::active_calls}) {
      if (element.${mem::correlation} === 0) continue;
      if ((this._${mem::transmit_state} === ${typ::state}.${enm::call} || this._${mem::transmit_state} === ${typ::state}.${enm::call_write}) && element.${mem::correlation} === this._${mem::send_slot}.${mem::correlation}) continue;
      if (element.${mem::timeout_ms} !== 0 && ((now - element.${mem::started_ms}) >>> 0) >= element.${mem::timeout_ms}) {
        element.${mem::source}.${fn::set_error}(${fn::make_error_response_timeout}());
        element.${mem::correlation} = 0;
      }
    }
  }

  ${fn::create_correlation}(): number {
    for (;;) {
      this._${mem::correlation_state} = (this._${mem::correlation_state} + 0x9e37) & 0xffff;
      let candidate = this._${mem::correlation_state};
      candidate ^= candidate >> 7;
      candidate = (candidate * 0x9e37) & 0xffff;
      candidate ^= candidate >> 9;
      candidate = (candidate * 0x85eb) & 0xffff;
      candidate ^= candidate >> 8;
      candidate = (candidate & 0xfffe) | ${correlation_parity};
      if (candidate === 0) continue;
      if (this.${fn::get_pending_message}(candidate) === null) return candidate;
    }
  }

  ${fn::get_pending_message}(correlation: number): ${cls::active_call_buffer_type}.${cls::element_type} | null {
    if (correlation === 0 || (correlation & 1) !== ${correlation_parity}) return null;
    for (const element of this._${mem::active_calls}) {
      if (element.${mem::correlation} === correlation) return element;
    }
    return null;
  }

  ${fn::finalize_pending_message}(element: ${cls::active_call_buffer_type}.${cls::element_type}): void {
    element.${mem::correlation} = 0;
  }
}
