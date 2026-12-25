// Codec types

export type ${typ::bool_type} = boolean;
export type ${typ::char_type} = string;
export type ${typ::u8_type} = number;
export type ${typ::i8_type} = number;
export type ${typ::u16_type} = number;
export type ${typ::i16_type} = number;
export type ${typ::u32_type} = number;
export type ${typ::i32_type} = number;
export type ${typ::u64_type} = bigint;
export type ${typ::i64_type} = bigint;
export type ${typ::f32_type} = number;
export type ${typ::f64_type} = number;
export type ${typ::size_type} = number;

export type ${typ::string_type} = string;
export type ${typ::bytes_type} = Uint8Array;
export type ${typ::list_type}<T> = T[];
export type ${typ::map_type}<K, V> = Map<K, V>;
export type ${typ::set_type}<T> = Set<T>;

const ${fn::text_encoder} = new TextEncoder();

export function ${fn::string_size}(self: ${typ::string_type}): number {
  return ${fn::text_encoder}.encode(self).length;
}

export function ${fn::string_data}(self: ${typ::string_type}): Uint8Array {
  return ${fn::text_encoder}.encode(self);
}

export function ${fn::string_reserve}(_self: ${typ::string_type}, _n: number): boolean {
  return true;
}

export function ${fn::string_resize}(_self: ${typ::string_type}, _n: number): boolean {
  return false;
}

export function ${fn::bytes_size}(self: ${typ::bytes_type}): number {
  return self.length;
}

export function ${fn::bytes_data}(self: ${typ::bytes_type}): Uint8Array {
  return self;
}

export function ${fn::bytes_reserve}(_self: ${typ::bytes_type}, _n: number): boolean {
  return true;
}

export function ${fn::bytes_resize}(_self: ${typ::bytes_type}, _n: number): boolean {
  return false;
}

export function ${fn::list_size}<T>(self: ${typ::list_type}<T>): number {
  return self.length;
}

export function ${fn::list_begin}<T>(self: ${typ::list_type}<T>): ${typ::list_cursor}<T> {
  return new ${typ::list_cursor}(self, 0);
}

export function ${fn::list_end}<T>(self: ${typ::list_type}<T>): ${typ::list_cursor}<T> {
  return new ${typ::list_cursor}(self, self.length);
}

export function ${fn::list_push_back}<T>(self: ${typ::list_type}<T>, value: T): void {
  self.push(value);
}

export function ${fn::list_reserve}<T>(_self: ${typ::list_type}<T>, _n: number): boolean {
  return true;
}

export function ${fn::list_clear}<T>(self: ${typ::list_type}<T>): void {
  self.length = 0;
}

export class ${typ::list_cursor}<T> {
  constructor(public items: T[], public index: number) {}
}

export function ${fn::list_iterator_value}<T>(self: ${typ::list_cursor}<T>): T {
  return self.items[self.index];
}

export function ${fn::list_iterator_next}<T>(self: ${typ::list_cursor}<T>): ${typ::list_cursor}<T> {
  return new ${typ::list_cursor}(self.items, self.index + 1);
}

export function ${fn::list_iterator_ne}<T>(self: ${typ::list_cursor}<T>, other: ${typ::list_cursor}<T>): boolean {
  return self.index !== other.index;
}

export function ${fn::map_size}<K, V>(self: ${typ::map_type}<K, V>): number {
  return self.size;
}

export function ${fn::map_begin}<K, V>(self: ${typ::map_type}<K, V>): ${typ::map_cursor}<K, V> {
  return new ${typ::map_cursor}([...self.entries()], 0);
}

export function ${fn::map_end}<K, V>(self: ${typ::map_type}<K, V>): ${typ::map_cursor}<K, V> {
  const items = [...self.entries()];
  return new ${typ::map_cursor}(items, items.length);
}

export function ${fn::map_insert}<K, V>(self: ${typ::map_type}<K, V>, key: K, value: V): void {
  self.set(key, value);
}

export function ${fn::map_clear}<K, V>(self: ${typ::map_type}<K, V>): void {
  self.clear();
}

export class ${typ::map_cursor}<K, V> {
  constructor(public items: [K, V][], public index: number) {}
}

export function ${fn::map_iterator_key}<K, V>(self: ${typ::map_cursor}<K, V>): K {
  return self.items[self.index][0];
}

export function ${fn::map_iterator_value}<K, V>(self: ${typ::map_cursor}<K, V>): V {
  return self.items[self.index][1];
}

export function ${fn::map_iterator_next}<K, V>(self: ${typ::map_cursor}<K, V>): ${typ::map_cursor}<K, V> {
  return new ${typ::map_cursor}(self.items, self.index + 1);
}

export function ${fn::map_iterator_ne}<K, V>(self: ${typ::map_cursor}<K, V>, other: ${typ::map_cursor}<K, V>): boolean {
  return self.index !== other.index;
}

export function ${fn::set_size}<T>(self: ${typ::set_type}<T>): number {
  return self.size;
}

export function ${fn::set_begin}<T>(self: ${typ::set_type}<T>): ${typ::set_cursor}<T> {
  return new ${typ::set_cursor}([...self], 0);
}

export function ${fn::set_end}<T>(self: ${typ::set_type}<T>): ${typ::set_cursor}<T> {
  const items = [...self];
  return new ${typ::set_cursor}(items, items.length);
}

export function ${fn::set_insert}<T>(self: ${typ::set_type}<T>, value: T): void {
  self.add(value);
}

export function ${fn::set_reserve}<T>(_self: ${typ::set_type}<T>, _n: number): boolean {
  return true;
}

export function ${fn::set_clear}<T>(self: ${typ::set_type}<T>): void {
  self.clear();
}

export class ${typ::set_cursor}<T> {
  constructor(public items: T[], public index: number) {}
}

export function ${fn::set_iterator_value}<T>(self: ${typ::set_cursor}<T>): T {
  return self.items[self.index];
}

export function ${fn::set_iterator_next}<T>(self: ${typ::set_cursor}<T>): ${typ::set_cursor}<T> {
  return new ${typ::set_cursor}(self.items, self.index + 1);
}

export function ${fn::set_iterator_ne}<T>(self: ${typ::set_cursor}<T>, other: ${typ::set_cursor}<T>): boolean {
  return self.index !== other.index;
}

export type ${typ::alternative_type} = readonly [number, unknown];

export function ${fn::make_alternative}(index: number, value: unknown): ${typ::alternative_type} {
  return [index, value];
}

export function ${fn::alternative_index}(self: ${typ::alternative_type}): number {
  return self[0];
}

export function ${fn::alternative_value}(self: ${typ::alternative_type}, _i: number): unknown {
  return self[1];
}

// Error

export enum ${cls::error_type} {
  ${enm::ok} = 0,
  ${enm::no_pending_message_slot} = 1,
  ${enm::response_timeout} = 2,
  ${enm::msg_too_long} = 3,
  ${enm::invalid_enum} = 4,
  ${enm::invalid_variant} = 5,
  ${enm::invalid_call_id} = 6,
  ${enm::incomplete} = 7,
  ${enm::api_not_bound} = 8,
  ${enm::buffer_busy} = 9,
  ${enm::transport_error} = 10,
  ${enm::internal_error} = 11,
}

export function ${fn::make_error_ok}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::ok};
}
export function ${fn::make_error_no_pending_message_slot}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::no_pending_message_slot};
}
export function ${fn::make_error_response_timeout}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::response_timeout};
}
export function ${fn::make_error_msg_too_long}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::msg_too_long};
}
export function ${fn::make_error_invalid_enum}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::invalid_enum};
}
export function ${fn::make_error_invalid_variant}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::invalid_variant};
}
export function ${fn::make_error_invalid_call_id}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::invalid_call_id};
}
export function ${fn::make_error_incomplete}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::incomplete};
}
export function ${fn::make_error_api_not_bound}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::api_not_bound};
}
export function ${fn::make_error_buffer_busy}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::buffer_busy};
}
export function ${fn::make_error_transport_error}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::transport_error};
}
export function ${fn::make_error_internal_error}(): ${cls::error_type} {
  return ${cls::error_type}.${enm::internal_error};
}

// Timing

export function ${fn::now_ms}(): number {
  return Math.floor(performance.now()) >>> 0;
}

// Buffer types

export class ${cls::message_buffer_type} {
  private _${mem::storage}: Uint8Array;

  constructor(capacity = 0) {
    this._${mem::storage} = new Uint8Array(0);
    void capacity;
  }

  size(): number {
    return this._${mem::storage}.length;
  }

  data(): Uint8Array {
    return this._${mem::storage}.subarray(0);
  }

  clear(): void {
    this._${mem::storage} = new Uint8Array(0);
  }

  resize(n: number): boolean {
    if (n === this._${mem::storage}.length) return true;
    const next = new Uint8Array(n);
    next.set(this._${mem::storage}.subarray(0, Math.min(n, this._${mem::storage}.length)));
    this._${mem::storage} = next;
    return true;
  }

  reserve(_n: number): boolean {
    return true;
  }

  view(offset: number, count: number): ${cls::message_buffer_type}.${cls::view_type} {
    return new ${cls::message_buffer_type}.${cls::view_type}(this, offset, count);
  }

  const_view(offset: number, count: number): ${cls::message_buffer_type}.${cls::const_view_type} {
    return new ${cls::message_buffer_type}.${cls::const_view_type}(this, offset, count);
  }
}


export namespace ${cls::message_buffer_type} {
  export class ${cls::view_type} {
    _${mem::owner}: ${cls::message_buffer_type};
    _${mem::offset}: number;
    _${mem::length}: number;

    constructor(owner: ${cls::message_buffer_type}, offset: number, length: number) {
      this._${mem::owner} = owner;
      this._${mem::offset} = offset;
      this._${mem::length} = length;
    }

    size(): number {
      return this._${mem::length};
    }

    empty(): boolean {
      return this._${mem::length} === 0;
    }

    data(): Uint8Array {
      return this._${mem::owner}.data().subarray(this._${mem::offset}, this._${mem::offset} + this._${mem::length});
    }

    get(i: number): number {
      return this._${mem::owner}.data()[this._${mem::offset} + i];
    }

    set(i: number, value: number): void {
      this._${mem::owner}.data()[this._${mem::offset} + i] = value & 0xff;
    }

    subview(start: number, count?: number): ${cls::view_type} {
      const off = start > this._${mem::length} ? this._${mem::length} : start;
      const avail = this._${mem::length} - off;
      const n = count === undefined ? avail : count > avail ? avail : count;
      return new ${cls::view_type}(this._${mem::owner}, this._${mem::offset} + off, n);
    }

    advance(n: number): void {
      if (n > this._${mem::length}) n = this._${mem::length};
      this._${mem::offset} += n;
      this._${mem::length} -= n;
    }
  }

  export class ${cls::const_view_type} extends ${cls::view_type} {
    constructor(owner: ${cls::message_buffer_type} | ${cls::view_type}, offset = 0, length = 0) {
      if (owner instanceof ${cls::view_type}) super(owner._${mem::owner}, owner._${mem::offset}, owner._${mem::length});
      else super(owner, offset, length);
    }

    override set(_i: number, _${mem::value}: number): void {
      throw new Error("const view");
    }

    override subview(start: number, count?: number): ${cls::const_view_type} {
      const off = start > this._${mem::length} ? this._${mem::length} : start;
      const avail = this._${mem::length} - off;
      const n = count === undefined ? avail : count > avail ? avail : count;
      return new ${cls::const_view_type}(this._${mem::owner}, this._${mem::offset} + off, n);
    }
  }
}

export class ${cls::active_call_buffer_type} {
  private _${mem::slots}: ${cls::active_call_buffer_type}.${cls::element_type}[] = [];

  size(): number {
    let count = 0;
    for (const element of this._${mem::slots}) {
      if (element.${mem::correlation} !== 0) count += 1;
    }
    return count;
  }

  insert(element: ${cls::active_call_buffer_type}.${cls::element_type}): boolean {
    for (let i = 0; i < this._${mem::slots}.length; ++i) {
      if (this._${mem::slots}[i].${mem::correlation} === 0) {
        this._${mem::slots}[i] = element;
        return true;
      }
    }
    this._${mem::slots}.push(element);
    return true;
  }

  begin(): ${cls::active_call_buffer_type}.${typ::iterator_type} {
    return new ${cls::active_call_buffer_type}.${typ::iterator_type}(this._${mem::slots}, 0);
  }

  end(): ${cls::active_call_buffer_type}.${typ::iterator_type} {
    return new ${cls::active_call_buffer_type}.${typ::iterator_type}(this._${mem::slots}, this._${mem::slots}.length);
  }

  [Symbol.iterator](): Iterator<${cls::active_call_buffer_type}.${cls::element_type}> {
    return this._${mem::slots}[Symbol.iterator]();
  }
}

export namespace ${cls::active_call_buffer_type} {
  export class ${typ::iterator_type} {
    constructor(private _${mem::slots}: ${cls::element_type}[], private _${mem::index}: number) {}

    value(): ${cls::element_type} {
      return this._${mem::slots}[this._${mem::index}];
    }

    next(): IteratorResult<${typ::iterator_type}> {
      this._${mem::index} += 1;
      if (this._${mem::index} >= this._${mem::slots}.length) return { value: this, done: true };
      return { value: this, done: false };
    }
  }

  export class ${cls::element_type} {
    constructor(public ${mem::correlation}: number, public ${mem::source}: any, public ${mem::timeout_ms}: number, public ${mem::started_ms}: number) {}
  }
}

// Result types

export class ${cls::result_source_type}<T> {
  _${mem::sink}: ${cls::result_sink_type}<T> | null = null;

  ${fn::set_value}(value?: T): void {
    if (this._${mem::sink} !== null) this._${mem::sink}._${fn::set_value}(value);
  }

  ${fn::set_error}(err: ${cls::error_type}): void {
    if (this._${mem::sink} !== null) this._${mem::sink}._${fn::set_error}(err);
  }
}

export class ${cls::result_sink_type}<T> {
  _${mem::source}: ${cls::result_source_type}<T> | null = null;
  private _${mem::on_result}: ((value?: T) => void) | null = null;
  private _${mem::on_error}: ((err: ${cls::error_type}) => void) | null = null;
  private _${mem::ready} = false;
  private _${mem::ok} = false;
  private _${mem::value}: T | undefined;
  private _${mem::err}: ${cls::error_type} | null = null;

  ${fn::on_result}(fn: (value?: T) => void): void {
    this._${mem::on_result} = fn;
    if (this._${mem::ok}) fn(this._${mem::value});
  }

  ${fn::on_error}(fn: (err: ${cls::error_type}) => void): void {
    this._${mem::on_error} = fn;
    if (this._${mem::err} !== null) fn(this._${mem::err});
  }

  _${fn::set_value}(value?: T): void {
    if (this._${mem::ready}) return;
    this._${mem::ready} = true;
    this._${mem::ok} = true;
    this._${mem::value} = value;
    if (this._${mem::on_result}) this._${mem::on_result}(value);
  }

  _${fn::set_error}(err: ${cls::error_type}): void {
    if (this._${mem::ready}) return;
    this._${mem::ready} = true;
    this._${mem::err} = err;
    if (this._${mem::on_error}) this._${mem::on_error}(err);
  }
}

export class ${cls::result_parts}<T> {
  constructor(public ${mem::sink}: ${cls::result_sink_type}<T>, public ${mem::source}: ${cls::result_source_type}<T>) {}
}

export function ${fn::make_result}<T>(): ${cls::result_parts}<T> {
  const parts = new ${cls::result_parts}<T>(new ${cls::result_sink_type}<T>(), new ${cls::result_source_type}<T>());
  parts.${mem::sink}._${mem::source} = parts.${mem::source};
  parts.${mem::source}._${mem::sink} = parts.${mem::sink};
  return parts;
}

export class ${cls::native_async_type}<T> {
  private _${mem::pending}: Promise<T | undefined> | null = null;

  constructor(private readonly _${mem::sink}: ${cls::result_sink_type}<T>) {}

  ${fn::release}(): ${cls::result_sink_type}<T> {
    return this._${mem::sink};
  }

  ${fn::on_result}(fn: (value?: T) => void): void {
    this._${mem::sink}.${fn::on_result}(fn);
  }

  ${fn::on_error}(fn: (err: ${cls::error_type}) => void): void {
    this._${mem::sink}.${fn::on_error}(fn);
  }

  then<TResult1 = T | undefined, TResult2 = never>(
    onfulfilled?: ((value: T | undefined) => TResult1 | PromiseLike<TResult1>) | null,
    onrejected?: ((reason: ${cls::error_type}) => TResult2 | PromiseLike<TResult2>) | null,
  ): Promise<TResult1 | TResult2> {
    return this._${fn::promise}().then(onfulfilled, onrejected);
  }

  private _${fn::promise}(): Promise<T | undefined> {
    if (this._${mem::pending} === null) {
      this._${mem::pending} = new Promise<T | undefined>((resolve, reject) => {
        this._${mem::sink}.${fn::on_result}((value) => resolve(value));
        this._${mem::sink}.${fn::on_error}((err) => reject(err));
      });
    }
    return this._${mem::pending};
  }
}

export function ${fn::result_to_native_async}<T>(sink: ${cls::result_sink_type}<T>): ${cls::native_async_type}<T> {
  return new ${cls::native_async_type}<T>(sink);
}

export function ${fn::native_async_to_result}<T>(value: ${cls::result_sink_type}<T> | ${cls::native_async_type}<T> | PromiseLike<T> | T): ${cls::result_sink_type}<T> {
  if (value instanceof ${cls::result_sink_type}) return value;
  if (value instanceof ${cls::native_async_type}) return value.${fn::release}();
  const parts = ${fn::make_result}<T>();
  if (value !== null && typeof value === "object" && "then" in value) {
    Promise.resolve(value as PromiseLike<T>).then(
      (result) => {
        parts.${mem::source}.${fn::set_value}(result);
      },
      (err: unknown) => {
        parts.${mem::source}.${fn::set_error}(typeof err === "number" ? err : ${fn::make_error_internal_error}());
      },
    );
    return parts.${mem::sink};
  }
  parts.${mem::source}.${fn::set_value}(value as T);
  return parts.${mem::sink};
}
