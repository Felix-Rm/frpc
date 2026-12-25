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

function ${fn::bytes_equal}(left: Uint8Array, right: Uint8Array): boolean {
  if (left.length !== right.length) return false;
  for (let i = 0; i < left.length; ++i) {
    if (left[i] !== right[i]) return false;
  }
  return true;
}

function ${fn::key_equal}(left: unknown, right: unknown): boolean {
  if (left instanceof ${typ::string_type} && right instanceof ${typ::string_type}) return ${fn::bytes_equal}(left.data(), right.data());
  if (left instanceof ${typ::bytes_type} && right instanceof ${typ::bytes_type}) return ${fn::bytes_equal}(left.data(), right.data());
  return left === right;
}

export class ${typ::string_type} {
  private _${mem::data}: Uint8Array;

  constructor(text: string | ${typ::string_type} = "") {
    this._${mem::data} = text instanceof ${typ::string_type} ? text._${mem::data}.slice() : new TextEncoder().encode(text);
  }

  size(): number {
    return this._${mem::data}.length;
  }

  data(): Uint8Array {
    return this._${mem::data};
  }

  reserve(_n: number): boolean {
    return true;
  }

  resize(n: number): boolean {
    const next = new Uint8Array(n);
    next.set(this._${mem::data}.subarray(0, Math.min(n, this._${mem::data}.length)));
    this._${mem::data} = next;
    return true;
  }
}

export class ${typ::bytes_type} {
  private _${mem::data}: Uint8Array;

  constructor(data: Uint8Array | ${typ::bytes_type} = new Uint8Array()) {
    this._${mem::data} = data instanceof ${typ::bytes_type} ? data._${mem::data}.slice() : data.slice();
  }

  size(): number {
    return this._${mem::data}.length;
  }

  data(): Uint8Array {
    return this._${mem::data};
  }

  reserve(_n: number): boolean {
    return true;
  }

  resize(n: number): boolean {
    const next = new Uint8Array(n);
    next.set(this._${mem::data}.subarray(0, Math.min(n, this._${mem::data}.length)));
    this._${mem::data} = next;
    return true;
  }
}

export class ${typ::list_type}<T> {
  private _${mem::items}: T[] = [];

  constructor(items: T[] = []) {
    this._${mem::items} = items.slice();
  }

  size(): number {
    return this._${mem::items}.length;
  }

  begin(): ${typ::list_type}.${typ::iterator_type}<T> {
    return new ${typ::list_type}.${typ::iterator_type}(this._${mem::items}, 0);
  }

  end(): ${typ::list_type}.${typ::iterator_type}<T> {
    return new ${typ::list_type}.${typ::iterator_type}(this._${mem::items}, this._${mem::items}.length);
  }

  [Symbol.iterator](): Iterator<T> {
    return this._${mem::items}[Symbol.iterator]();
  }

  push_back(value: T): void {
    this._${mem::items}.push(value);
  }

  reserve(_n: number): boolean {
    return true;
  }

  clear(): void {
    this._${mem::items} = [];
  }
}

export namespace ${typ::list_type} {
  export class ${typ::iterator_type}<T> {
    constructor(private _${mem::items}: T[], private _${mem::index}: number) {}

    value(): T {
      return this._${mem::items}[this._${mem::index}];
    }

    next(): IteratorResult<${typ::iterator_type}<T>> {
      this._${mem::index} += 1;
      if (this._${mem::index} >= this._${mem::items}.length) return { value: this, done: true };
      return { value: this, done: false };
    }
  }
}

export class ${typ::map_type}<K, V> {
  private _${mem::entries}: { key: K; value: V }[] = [];

  size(): number {
    return this._${mem::entries}.length;
  }

  begin(): ${typ::map_type}.${typ::iterator_type}<K, V> {
    return new ${typ::map_type}.${typ::iterator_type}(this._${mem::entries}, 0);
  }

  end(): ${typ::map_type}.${typ::iterator_type}<K, V> {
    return new ${typ::map_type}.${typ::iterator_type}(this._${mem::entries}, this._${mem::entries}.length);
  }

  [Symbol.iterator](): Iterator<${typ::map_type}.${typ::iterator_type}<K, V>> {
    return new ${typ::map_type}.${typ::iterator_type}(this._${mem::entries}, -1);
  }

  insert(key: K, value: V): void {
    const index = this._${mem::entries}.findIndex((entry) => ${fn::key_equal}(entry.key, key));
    if (index >= 0) this._${mem::entries}[index] = { key, value };
    else this._${mem::entries}.push({ key, value });
  }

  clear(): void {
    this._${mem::entries} = [];
  }
}

export namespace ${typ::map_type} {
  export class ${typ::iterator_type}<K, V> {
    constructor(private _${mem::entries}: { key: K; value: V }[], private _${mem::index}: number) {}

    key(): K {
      return this._${mem::entries}[this._${mem::index}].key;
    }

    value(): V {
      return this._${mem::entries}[this._${mem::index}].value;
    }

    next(): IteratorResult<${typ::iterator_type}<K, V>> {
      this._${mem::index} += 1;
      if (this._${mem::index} >= this._${mem::entries}.length) return { value: this, done: true };
      return { value: this, done: false };
    }
  }
}

export class ${typ::alternative_type} {
  constructor(private _${mem::active} = 0, private _${mem::held}: unknown = undefined) {}

  index(): number {
    return this._${mem::active};
  }

  value(_i: number): unknown {
    return this._${mem::held};
  }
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
    return this._${mem::storage};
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
  private _${mem::pending}: Promise<T | undefined> | null = null;
  private _${mem::resolve}: ((value: T | undefined) => void) | null = null;
  private _${mem::reject}: ((err: ${cls::error_type}) => void) | null = null;

  then<TResult1 = T | undefined, TResult2 = never>(
    onfulfilled?: ((value: T | undefined) => TResult1 | PromiseLike<TResult1>) | null,
    onrejected?: ((reason: ${cls::error_type}) => TResult2 | PromiseLike<TResult2>) | null,
  ): Promise<TResult1 | TResult2> {
    return this._${fn::promise}().then(onfulfilled, onrejected);
  }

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
    if (this._${mem::resolve} !== null) this._${mem::resolve}(value);
  }

  _${fn::set_error}(err: ${cls::error_type}): void {
    if (this._${mem::ready}) return;
    this._${mem::ready} = true;
    this._${mem::err} = err;
    if (this._${mem::on_error}) this._${mem::on_error}(err);
    if (this._${mem::reject} !== null) this._${mem::reject}(err);
  }

  private _${fn::promise}(): Promise<T | undefined> {
    if (this._${mem::pending} === null) {
      this._${mem::pending} = new Promise<T | undefined>((resolve, reject) => {
        this._${mem::resolve} = resolve;
        this._${mem::reject} = reject;
        if (!this._${mem::ready}) return;
        if (this._${mem::err} !== null) reject(this._${mem::err});
        else resolve(this._${mem::value});
      });
    }
    return this._${mem::pending};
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
