# API surface YAML

Defines the shared RPC contract: who talks, which types exist, and which calls exist.

Identifiers are lowercased (uppercase in the file warns at codegen).

## Overview

```yaml
version: "1.0.0"
participants:
  - client
  - server
data_types: { ... }
api: [ ... ]
```

- `version` - `MAJOR.MINOR.PATCH` string (mismatch detection)
- `participants` - non-empty list of names
- `data_types` - optional named types (default `{}`)
- `api` - leaves and/or namespaces

## Builtin types

```yaml
# primitives
bool, i8, i16, i32, i64, u8, u16, u32, u64, f32, f64, string, bytes

# containers (as type strings)
list[i32]
map[string, token]
list[login_result]    # alternatives allowed in list/map values
```

`void` only as `returns: void` (empty response, still a round-trip).
Map keys: `string`, `bytes`, or an integer builtin.

## Struct

```yaml
token:
  kind: struct
  fields:
    value: string
    expires_at: i64
```

File order of `fields` is serialize order.

## Enum

```yaml
status:
  kind: enum
  variants: [ok, err, pending]
```

Name-only variants. Wire tag = hash(name), not position.

## Alternative

```yaml
login_result:
  kind: alternative
  variants:
    ok: token
    err: string
```

Tagged union. Wire: hash(variant name) then payload. Only via `data_types` (no inline form).

## Leaf RPC

```yaml
- name: ping
  from: client
  to: server
  args: {}
  returns: void
  timeout: 1000

- name: log_event
  from: client
  to: server
  args:
    message: string
  oneway: true
```

Required: `name`, `from`, `to`, `args`. Exactly one of `returns` or `oneway: true`.
Optional `timeout` (ms) only with `returns`. `from` != `to`, both in `participants`.

## Namespace

```yaml
- namespace: auth
  api:
    - name: login
      from: client
      to: server
      args:
        user: string
        pass: string
      returns: login_result
```

FQN is dotted, e.g. `auth.login`. Nesting may recurse.

## Full example

[examples/demo.frpc.yaml](../examples/demo.frpc.yaml)
