import keyword

from frpc.ir.leaves import leaf_path
from frpc.codegen.names import Names
from frpc.ir.model import RpcLeaf


def ident(names: Names, name: str) -> str:
    styled = names.field(name)
    return f"{styled}_" if keyword.iskeyword(styled) else styled


def internal_send(names: Names, leaf: RpcLeaf, name_prefix: str) -> str:
    return names.private_fn(name_prefix, f"internal_send_{leaf_path(leaf)}")


def internal_receive(names: Names, leaf: RpcLeaf, name_prefix: str) -> str:
    return names.private_fn(name_prefix, f"internal_receive_{leaf_path(leaf)}")


def internal_reply(names: Names, leaf: RpcLeaf, name_prefix: str) -> str:
    return names.private_fn(name_prefix, f"internal_reply_{leaf_path(leaf)}")


def glue(names: Names, name: str, name_prefix: str) -> str:
    return names.connector_fn(name, name_prefix)


def dispatch(names: Names, leaf: RpcLeaf) -> str:
    parts = leaf.fqn.split(".")
    path = [names.field(part) for part in parts[:-1]]
    method = names.field(leaf.name)
    if not path:
        return f"self.{method}"
    return ".".join(["self", *path]) + f".{method}"
