# Endpoint

An endpoint YAML tells `frpc-generate` what to emit for one local participant in one language.

```bash
uv run frpc-generate examples/demo.endpoint.python.yml
```

```yaml
api: demo.frpc.yaml
participants:
  self: client
  remote: server
generation:
  language: python
  prefix: frpc
  codestyle:
    classes: PascalCase
    functions: snake_case
    types: PascalCase
    members: m_snake_case
    enums: PascalCase
  files:
    # six required roles
```

| key | role |
| --- | --- |
| `api` | path to the API surface YAML |
| `participants.self` | local participant; must exist on the surface |
| `participants.remote` | peer participant; must exist on the surface and differ from `self` |
| `generation.language` | `cpp`, `python`, `typescript`, or `javascript` |
| `generation.prefix` | optional name prefix for generated helper and codec names; default `frpc` |
| `generation.codestyle` | required naming for classes, functions, types, members, and enum variants |
| `generation.files` | the six output roles listed below |

Allowed `codestyle` values are `snake_case`, `camelCase`, `PascalCase`, and `m_snake_case`. Paths under `files` are relative to the endpoint file, or absolute.

## File roles

All six roles are required.

```yaml
files:
  outbound-api: {}   # calls from self to remote
  inbound-api: {}    # calls from remote to self
  connector: {}
  codec: {}
  types: {}
  frpc_config: {}
```

Every key listed for the chosen language must be present. Extra keys are errors.

`user-defined` is required on `codec` and `frpc_config`, and is rejected on the other roles. `false` writes the generated or shipped file. `true` leaves the existing file at that path or header.

`frpc_config` is a language source file, not YAML. Its required exports are in [config.md](config.md). The shipped defaults live under `src/frpc/resources/`.

`classname` names the generated type. C++ also places that type in `namespace`.

## C++

C++ emits a header for every role. `outbound-api`, `inbound-api`, and `connector` also emit a `.cpp` source. Those three roles, plus `codec` and `frpc_config`, emit an `.ipp` implementation header.

| role | keys |
| --- | --- |
| `types` | `classname`, `namespace`, `import`, `header` |
| `outbound-api`, `inbound-api`, `connector` | `classname`, `namespace`, `import`, `header`, `source`, `impl`, `impl-import` |
| `codec`, `frpc_config` | `classname`, `namespace`, `import`, `header`, `impl`, `impl-import`, `user-defined` |

`header`, `source`, and `impl` are output paths. `import` is the string written into `#include` lines that include the public header. `impl-import` is the string written into the `#include` of the `.ipp`.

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
      header: generated/client_server/outbound_api.hpp
      source: generated/client_server/outbound_api.cpp
      impl: generated/client_server/outbound_api.ipp
      impl-import: generated/client_server/outbound_api.ipp
    inbound-api:
      classname: InboundApi
      namespace: myproj::rpc
      import: generated/client_server/inbound_api.hpp
      header: generated/client_server/inbound_api.hpp
      source: generated/client_server/inbound_api.cpp
      impl: generated/client_server/inbound_api.ipp
      impl-import: generated/client_server/inbound_api.ipp
    connector:
      classname: Connector
      namespace: myproj::rpc
      import: generated/frpc_connector.hpp
      header: generated/frpc_connector.hpp
      source: generated/frpc_connector.cpp
      impl: generated/frpc_connector.ipp
      impl-import: generated/frpc_connector.ipp
    codec:
      classname: Codec
      namespace: myproj::rpc
      import: generated/client_server/codec.hpp
      header: generated/client_server/codec.hpp
      impl: generated/client_server/codec.ipp
      impl-import: generated/client_server/codec.ipp
      user-defined: false
    types:
      classname: Types
      namespace: myproj::rpc
      import: generated/client_server/types.hpp
      header: generated/client_server/types.hpp
    frpc_config:
      classname: FrpcConfig
      namespace: myproj::rpc
      import: generated/frpc_config.hpp
      header: generated/frpc_config.hpp
      impl: generated/frpc_config.ipp
      impl-import: generated/frpc_config.ipp
      user-defined: false
```

## Python, TypeScript, and JavaScript

| role | keys |
| --- | --- |
| `outbound-api`, `inbound-api`, `connector`, `types` | `classname`, `import`, `path` |
| `codec`, `frpc_config` | `classname`, `import`, `path`, `user-defined` |

`namespace` is not valid for these languages. `path` is the output file.

For TypeScript and JavaScript, `import` is the module specifier written into generated `import` statements. TypeScript paths end in `.ts`. JavaScript paths end in `.js`, every generated JavaScript file must share one directory, and `tsc` must be on `PATH`. JavaScript generation compiles the TypeScript sources and writes the `.js` files.

For Python, `import` is still required. Generated files import sibling modules from the configured `path` locations, so a module in the same directory is imported as `.types`.

Python example: [examples/demo.endpoint.python.yml](../examples/demo.endpoint.python.yml)

```yaml
generation:
  language: typescript
  codestyle:
    classes: PascalCase
    functions: camelCase
    types: PascalCase
    members: camelCase
    enums: PascalCase
  files:
    outbound-api:
      classname: OutboundApi
      import: ./outbound-api.js
      path: generated/outbound-api.ts
    inbound-api:
      classname: InboundApi
      import: ./inbound-api.js
      path: generated/inbound-api.ts
    connector:
      classname: Connector
      import: ./connector.js
      path: generated/connector.ts
    codec:
      classname: Codec
      import: ./codec.js
      path: generated/codec.ts
      user-defined: false
    types:
      classname: Types
      import: ./types.js
      path: generated/types.ts
    frpc_config:
      classname: FrpcConfig
      import: ./config.js
      path: generated/config.ts
      user-defined: false
```

A JavaScript endpoint uses the same keys and `.js` paths and import specifiers.
