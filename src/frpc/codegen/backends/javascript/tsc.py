import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from frpc.issue import Issue

_CONNECTOR_STUB = """\
export class Connector {}
export class Codec {
  static [key: string]: any;
}
export class Token {
  value!: unknown;
  expires_at!: bigint;
}
export enum Status {
  ok = 0,
  err = 1,
  pending = 2,
}
export type LoginResult = unknown;
export type ListString = unknown;
"""

_CONFIG_STUB = """\
export enum error_type {
  ok = 0,
  no_pending_message_slot = 1,
  response_timeout = 2,
  msg_too_long = 3,
  invalid_enum = 4,
  invalid_variant = 5,
  invalid_call_id = 6,
  incomplete = 7,
  api_not_bound = 8,
  buffer_busy = 9,
  transport_error = 10,
  internal_error = 11,
}
export function make_error_ok(): error_type { return error_type.ok; }
export function make_error_no_pending_message_slot(): error_type { return error_type.no_pending_message_slot; }
export function make_error_response_timeout(): error_type { return error_type.response_timeout; }
export function make_error_msg_too_long(): error_type { return error_type.msg_too_long; }
export function make_error_invalid_enum(): error_type { return error_type.invalid_enum; }
export function make_error_invalid_variant(): error_type { return error_type.invalid_variant; }
export function make_error_invalid_call_id(): error_type { return error_type.invalid_call_id; }
export function make_error_incomplete(): error_type { return error_type.incomplete; }
export function make_error_api_not_bound(): error_type { return error_type.api_not_bound; }
export function make_error_buffer_busy(): error_type { return error_type.buffer_busy; }
export function make_error_transport_error(): error_type { return error_type.transport_error; }
export function make_error_internal_error(): error_type { return error_type.internal_error; }
export function now_ms(): number { return 0; }
export class string_type {
  constructor(_text: string | string_type = "") {}
  size(): number { return 0; }
  data(): Uint8Array { return new Uint8Array(); }
  reserve(_n: number): boolean { return true; }
  resize(_n: number): boolean { return true; }
}
export class bytes_type {
  constructor(_data: Uint8Array | bytes_type = new Uint8Array()) {}
  size(): number { return 0; }
  data(): Uint8Array { return new Uint8Array(); }
  reserve(_n: number): boolean { return true; }
  resize(_n: number): boolean { return true; }
}
export class list_type<T> {
  constructor(_items: T[] = []) {}
  size(): number { return 0; }
  begin(): list_type.iterator_type<T> { return new list_type.iterator_type<T>(); }
  end(): list_type.iterator_type<T> { return new list_type.iterator_type<T>(); }
  [Symbol.iterator](): Iterator<T> { return [][Symbol.iterator](); }
  push_back(_value: T): void {}
  reserve(_n: number): boolean { return true; }
  clear(): void {}
}
export namespace list_type {
  export class iterator_type<T> {
    value(): T { return undefined as T; }
    next(): IteratorResult<iterator_type<T>> { return { value: this, done: true }; }
  }
}
export class map_type<K, V> {
  size(): number { return 0; }
  begin(): map_type.iterator_type<K, V> { return new map_type.iterator_type<K, V>(); }
  end(): map_type.iterator_type<K, V> { return new map_type.iterator_type<K, V>(); }
  [Symbol.iterator](): Iterator<map_type.iterator_type<K, V>> { return new map_type.iterator_type<K, V>(); }
  insert(_key: K, _value: V): void {}
  clear(): void {}
}
export namespace map_type {
  export class iterator_type<K, V> {
    key(): K { return undefined as K; }
    value(): V { return undefined as V; }
    next(): IteratorResult<iterator_type<K, V>> { return { value: this, done: true }; }
  }
}
export class alternative_type {
  constructor(_index = 0, _value: unknown = undefined) {}
  index(): number { return 0; }
  value(_i: number): unknown { return undefined; }
}
export class message_buffer_type {
  storage: Uint8Array = new Uint8Array();
  clear(): void {}
  resize(_n: number): boolean { return true; }
  reserve(_n: number): boolean { return true; }
  size(): number { return 0; }
  data(): Uint8Array { return this.storage; }
  view(_o: number, _c: number): message_buffer_type.view_type { return new message_buffer_type.view_type(); }
  const_view(_o: number, _c: number): message_buffer_type.const_view_type { return new message_buffer_type.const_view_type(); }
}
export namespace message_buffer_type {
  export class view_type {
    offset = 0;
    size(): number { return 0; }
    empty(): boolean { return true; }
    data(): Uint8Array { return new Uint8Array(); }
    get(_i: number): number { return 0; }
    set(_i: number, _v: number): void {}
    subview(_start: number, _count?: number): view_type { return this; }
    advance(_n: number): void {}
  }
  export class const_view_type extends view_type {}
}
export class result_source_type<T> {
  set_value(_value?: T): void {}
  set_error(_err: error_type): void {}
}
export class result_sink_type<T> {
  on_result(_fn: (value?: T) => void): void {}
  on_error(_fn: (err: error_type) => void): void {}
}
export class result_parts<T> {
  constructor(public sink: result_sink_type<T>, public source: result_source_type<T>) {}
}
export function make_result<T>(): result_parts<T> { return new result_parts<T>(new result_sink_type<T>(), new result_source_type<T>()); }
export class active_call_buffer_type {
  size(): number { return 0; }
  insert(_element: active_call_buffer_type.element_type): boolean { return true; }
}
export namespace active_call_buffer_type {
  export class element_type {
    correlation = 0;
    source!: result_source_type<unknown>;
    timeout_ms = 0;
    started_ms = 0;
  }
}
"""


def compile_typescript_file(
    ts_path: Path,
    js_path: Path,
    *,
    source_text: str | None = None,
    extra_modules: dict[str, Path] | None = None,
) -> list[Issue]:
    if shutil.which("tsc") is None:
        return [Issue.error("tsc not found on PATH; required when generating javascript")]

    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        staged = work / f"{js_path.stem}.ts"
        try:
            text = source_text if source_text is not None else ts_path.read_text(encoding="utf-8")
            staged.write_text(text, encoding="utf-8")
        except OSError as e:
            return [Issue.error(f"failed to stage TypeScript for {js_path}: {e}")]

        if extra_modules:
            for name, src in extra_modules.items():
                try:
                    (work / name).write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
                except OSError as e:
                    return [Issue.error(f"failed to stage {name}: {e}")]

        for match in re.findall(r"""from ['"](\./[^'"]+)\.js['"]""", text):
            stem = Path(match).name
            dest = work / f"{stem}.ts"
            if dest.exists():
                continue
            dest.write_text(_CONNECTOR_STUB if "config" not in stem else _CONFIG_STUB, encoding="utf-8")

        if "./connector.js" in text or "./frpc-connector.js" in text:
            stub_name = "connector.ts" if "./connector.js" in text else "frpc-connector.ts"
            stub_path = work / stub_name
            if not stub_path.exists():
                stub_path.write_text(_CONNECTOR_STUB, encoding="utf-8")

        out_dir = work / "out"
        out_dir.mkdir()
        proc = subprocess.run(
            [
                "tsc",
                str(staged),
                "--target",
                "ES2022",
                "--module",
                "ESNext",
                "--strict",
                "false",
                "--skipLibCheck",
                "--outDir",
                str(out_dir),
            ],
            capture_output=True,
            text=True,
            check=False,
        )

        produced = out_dir / f"{js_path.stem}.js"
        if not produced.is_file():
            matches = [p for p in out_dir.rglob("*.js") if p.name == f"{js_path.stem}.js"]
            if len(matches) == 1:
                produced = matches[0]
            else:
                detail = (proc.stderr or proc.stdout or "unknown error").strip()
                return [Issue.error(f"tsc failed for {ts_path.name}: {detail}")]

        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout or "unknown error").strip()
            return [Issue.error(f"tsc failed for {ts_path.name}: {detail}")]

        try:
            js_path.parent.mkdir(parents=True, exist_ok=True)
            js_path.write_text(produced.read_text(encoding="utf-8"), encoding="utf-8")
        except OSError as e:
            return [Issue.error(f"failed to write {js_path}: {e}")]
    return []


def compile_typescript_project(files: dict[str, str], out_dir: Path) -> list[Issue]:
    if shutil.which("tsc") is None:
        return [Issue.error("tsc not found on PATH; required when generating javascript")]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        staged: list[str] = []
        try:
            for name, text in files.items():
                path = work / name
                path.write_text(text, encoding="utf-8")
                staged.append(str(path))
        except OSError as e:
            return [Issue.error(f"failed to stage TypeScript project: {e}")]
        js_out = work / "out"
        js_out.mkdir()
        proc = subprocess.run(
            [
                "tsc",
                *staged,
                "--target",
                "ES2022",
                "--module",
                "ESNext",
                "--moduleResolution",
                "bundler",
                "--strict",
                "false",
                "--skipLibCheck",
                "--outDir",
                str(js_out),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        produced = list(js_out.rglob("*.js"))
        if proc.returncode != 0 or not produced:
            detail = (proc.stderr or proc.stdout or "unknown error").strip()
            return [Issue.error(f"tsc failed for javascript project: {detail}")]
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            for src in produced:
                (out_dir / src.name).write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
        except OSError as e:
            return [Issue.error(f"failed to write javascript project: {e}")]
    return []
