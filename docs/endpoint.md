# Endpoint YAML

Tells `frpc-generate` what to build for one local peer in one language.

```bash
uv run frpc-generate <endpoint.yml>
```

## Target

```yaml
api: demo.frpc.yaml
participants:
  self: client
  remote: server
generation:
  language: cpp    # cpp | python | typescript | javascript
  codestyle:
    classes: PascalCase
    functions: snake_case
    types: PascalCase
    members: m_snake_case
    enums: PascalCase
  files: { ... }   # shape depends on language (see below)
```

- `api` - path to the API surface YAML
- `participants.self` / `participants.remote` - must be participants in the surface
- `generation.codestyle` - required; naming for generated classes, functions, types, members, and enum variants (`snake_case` | `camelCase` | `PascalCase` | `m_snake_case`)
- Paths under `files` are relative to the endpoint file (or absolute)

## File roles

All six roles are required. Keys on each entry differ by language; every key listed for that language must be set (no omission, no defaults). Header, source, and impl splits apply only to C++.

```yaml
files:
  outbound-api: { ... }   # self -> remote
  inbound-api: { ... }    # remote -> self
  connector: { ... }
  codec: { ... }
  types: { ... }
  frpc_config: { ... }
```

`user-defined` is only valid on `codec` and `frpc_config` (and must be present there).

`frpc_config` is a language source file, not YAML. Type aliases (`*_type`) are module-scoped. Defaults ship under `resources/{cpp,python,typescript}/`. Required exports: [config.md](config.md).

---

## C++ (`language: cpp`)

Keys per entry (all required):

| role | keys |
| --- | --- |
| `outbound-api`, `inbound-api`, `connector`, `types` | `classname`, `namespace`, `import`, `path` |
| `codec`, `frpc_config` | `classname`, `namespace`, `import`, `path`, `user-defined` |

```yaml
generation:
  language: cpp
  codestyle:
    classes: PascalCase
    functions: snake_case
    types: PascalCase
    members: m_snake_case
    enums: PascalCase
  files:
    outbound-api:
      classname: OutboundApi
      namespace: myproj::rpc
      import: generated/client_server/outbound_api.hpp
      path: generated/client_server/outbound_api.hpp
    inbound-api:
      classname: InboundApi
      namespace: myproj::rpc
      import: generated/client_server/inbound_api.hpp
      path: generated/client_server/inbound_api.hpp
    connector:
      classname: Connector
      namespace: frpc
      import: generated/frpc_connector.hpp
      path: generated/frpc_connector.hpp
    codec:
      classname: Codec
      namespace: myproj::rpc
      import: generated/client_server/codec.hpp
      path: generated/client_server/codec.hpp
      user-defined: true
    types:
      classname: Types
      namespace: myproj::rpc
      import: generated/client_server/types.hpp
      path: generated/client_server/types.hpp
    frpc_config:
      classname: FrpcConfig
      namespace: frpc
      import: generated/frpc_config.hpp
      path: generated/frpc_config.hpp
      user-defined: true
```

---

## Python (`language: python`)

Keys per entry (all required):

| role | keys |
| --- | --- |
| `outbound-api`, `inbound-api`, `connector`, `types` | `classname`, `import`, `path` |
| `codec`, `frpc_config` | `classname`, `import`, `path`, `user-defined` |

`namespace` is not valid for Python. `import` is the full module path. Generated Python files import sibling modules relatively, so `generated.client_server.types` is written as `.types`.

```yaml
generation:
  language: python
  codestyle:
    classes: PascalCase
    functions: snake_case
    types: PascalCase
    members: m_snake_case
    enums: PascalCase
  files:
    outbound-api:
      classname: OutboundApi
      import: generated.client_server.outbound_api
      path: generated/client_server/outbound_api.py
    inbound-api:
      classname: InboundApi
      import: generated.client_server.inbound_api
      path: generated/client_server/inbound_api.py
    connector:
      classname: Connector
      import: generated.frpc_connector
      path: generated/frpc_connector.py
    codec:
      classname: Codec
      import: generated.client_server.codec
      path: generated/client_server/codec.py
      user-defined: true
    types:
      classname: Types
      import: generated.client_server.types
      path: generated/client_server/types.py
    frpc_config:
      classname: FrpcConfig
      import: generated.frpc_config
      path: generated/frpc_config.py
      user-defined: true
```

---

## TypeScript (`language: typescript`)

Keys per entry (all required):

| role | keys |
| --- | --- |
| `outbound-api`, `inbound-api`, `connector`, `types` | `classname`, `import`, `path` |
| `codec`, `frpc_config` | `classname`, `import`, `path`, `user-defined` |

`namespace` is not valid for TypeScript. Type aliases stay module-level; consumers qualify with `import type * as FrpcConfig from '...'` if desired.

```yaml
generation:
  language: typescript
  codestyle:
    classes: PascalCase
    functions: snake_case
    types: PascalCase
    members: m_snake_case
    enums: PascalCase
  files:
    outbound-api:
      classname: OutboundApi
      import: ./generated/client_server/outbound-api.js
      path: generated/client_server/outbound-api.ts
    inbound-api:
      classname: InboundApi
      import: ./generated/client_server/inbound-api.js
      path: generated/client_server/inbound-api.ts
    connector:
      classname: Connector
      import: ./generated/frpc-connector.js
      path: generated/frpc-connector.ts
    codec:
      classname: Codec
      import: ./generated/client_server/codec.js
      path: generated/client_server/codec.ts
      user-defined: true
    types:
      classname: Types
      import: ./generated/client_server/types.js
      path: generated/client_server/types.ts
    frpc_config:
      classname: FrpcConfig
      import: ./generated/frpc-config.js
      path: generated/frpc-config.ts
      user-defined: true
```

---

## JavaScript (`language: javascript`)

Same keys as TypeScript. Authored/default sources are TypeScript; `frpc-generate` runs system `tsc` (must be on `PATH`) and writes `.js`.

Keys per entry (all required):

| role | keys |
| --- | --- |
| `outbound-api`, `inbound-api`, `connector`, `types` | `classname`, `import`, `path` |
| `codec`, `frpc_config` | `classname`, `import`, `path`, `user-defined` |

`namespace` is not valid for JavaScript.

```yaml
generation:
  language: javascript
  codestyle:
    classes: PascalCase
    functions: snake_case
    types: PascalCase
    members: m_snake_case
    enums: PascalCase
  files:
    outbound-api:
      classname: OutboundApi
      import: ./generated/client_server/outbound-api.js
      path: generated/client_server/outbound-api.js
    inbound-api:
      classname: InboundApi
      import: ./generated/client_server/inbound-api.js
      path: generated/client_server/inbound-api.js
    connector:
      classname: Connector
      import: ./generated/frpc-connector.js
      path: generated/frpc-connector.js
    codec:
      classname: Codec
      import: ./generated/client_server/codec.js
      path: generated/client_server/codec.js
      user-defined: true
    types:
      classname: Types
      import: ./generated/client_server/types.js
      path: generated/client_server/types.js
    frpc_config:
      classname: FrpcConfig
      import: ./generated/frpc-config.js
      path: generated/frpc-config.js
      user-defined: true
```
