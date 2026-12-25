# frpc

Multi-language RPC defined by a YAML API surface.

Write one surface for the network, then one endpoint per local participant. `frpc-generate` emits the types, codec, connector, and call and handler APIs for that endpoint.

## Generate

Python 3.14 or newer.

```bash
uv sync
uv run frpc-generate examples/demo.endpoint.python.yml
```

A published wheel is attached to the GitHub release for the package version. JavaScript generation needs `tsc` on `PATH`.

## Docs

| document | contents |
| --- | --- |
| [docs/api-surface.md](docs/api-surface.md) | participants, types, and RPC leaves |
| [docs/endpoint.md](docs/endpoint.md) | language, naming, and output files for one peer |
| [docs/config.md](docs/config.md) | runtime types and functions that generated code calls |

The demo surface is [examples/demo.frpc.yaml](examples/demo.frpc.yaml). The matching Python endpoint is [examples/demo.endpoint.python.yml](examples/demo.endpoint.python.yml).

## Runtime

Implement the inbound API with your handlers. Each handler returns a native async result, which the generated mixin converts to a result sink, so a handler can finish later. Construct the outbound API, the inbound API, and the generated connector, passing a write function that sends one buffer view and returns a native async result. The write function should copy the view before it completes, because the connector reuses that buffer as soon as the write finishes. Calls return a native async result that can be awaited. Feed incoming bytes to the connector with `receive_data`. The two participants issue disjoint correlation ids: the name that sorts first uses even ids, and the other uses odd ids. Strings, bytes, lists, maps, sets, and alternatives use the language's native types in the shipped config.

A custom `frpc_config` or codec must satisfy the contract in [docs/config.md](docs/config.md).
