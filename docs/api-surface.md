# API surface

The API surface is the shared contract for one RPC network: who the participants are, which types exist, and which calls those participants may make.

```yaml
version: "1.0.0"
participants:
  - client
  - server
data_types: {}
api: []
```

| key | role |
| --- | --- |
| `version` | required `MAJOR.MINOR.PATCH` string, for example `"1.0.0"` |
| `participants` | non-empty list of participant names |
| `data_types` | optional mapping of named types; omitted means `{}` |
| `api` | required list of RPC leaves and namespaces |

Identifiers are stored in lowercase. An uppercase letter in a name, field, variant, participant, or namespace is lowercased and reported as a warning.

Unknown keys are errors. Named types must be acyclic, and every named type used by a field, argument, or return must exist.

## Types

Builtin type strings:

| kind | names |
| --- | --- |
| primitives | `bool`, `i8`, `i16`, `i32`, `i64`, `u8`, `u16`, `u32`, `u64`, `f32`, `f64`, `string`, `bytes` |
| containers | `list[T]`, `map[K, V]`, `set[T]` |

`T` and `V` may be a builtin, a named type, or another container. Map keys and set elements are `string`, `bytes`, or an integer builtin. A set is encoded as a count followed by that many elements. Element order is not significant. `void` is allowed only as `returns: void`. That call still waits for an empty reply.

```yaml
list[i32]
map[string, token]
set[string]
list[login_result]
```

### Struct

```yaml
token:
  kind: struct
  fields:
    value: string
    expires_at: i64
```

Fields are encoded in file order.

### Enum

```yaml
status:
  kind: enum
  variants: [ok, err, pending]
```

Variants are names only. The wire tag is derived from the variant name, not from its position in the list.

### Alternative

```yaml
login_result:
  kind: alternative
  variants:
    ok: token
    err: string
```

An alternative is a tagged union declared in `data_types`. The wire form is the variant-name tag, then that variant's payload.

## Calls

Each leaf is one directed RPC.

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

| key | role |
| --- | --- |
| `name`, `from`, `to`, `args` | required |
| `returns` or `oneway: true` | exactly one of these |
| `timeout` | optional milliseconds; allowed only with `returns` |

`from` and `to` must be different participants from the surface. `args` is a mapping of argument name to type string; file order is encode order. `args: {}` or `args:` with no entries means the call takes no arguments.

`returns: void` is an empty round-trip. `oneway: true` sends the arguments and does not wait for a reply.

When `timeout` is omitted, or set to `0`, a reply call has no timeout. A positive value is the timeout in milliseconds. Pending timeouts are checked when the connector receives data.

The same name may appear twice when the direction differs. One fully qualified name in one direction may appear only once.

## Namespaces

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

Namespaces nest. The fully qualified name is dotted, for example `auth.login`.

## Full example

[examples/demo.frpc.yaml](../examples/demo.frpc.yaml)
