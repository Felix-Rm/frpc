from frpc.ir.hashutil import choose_enum_tags
from frpc.ir.model import Ir, NamespaceNode, RpcLeaf


def iter_leaves(node: NamespaceNode) -> list[RpcLeaf]:
    out = list(node.leaves)
    for child in node.children.values():
        out.extend(iter_leaves(child))
    return out


def leaf_path(leaf: RpcLeaf) -> str:
    return leaf.fqn.replace(".", "_")


def collect_pair_leaves(ir: Ir) -> list[RpcLeaf]:
    return [*iter_leaves(ir.call_tree.root), *iter_leaves(ir.handler_tree.root)]


def unique_leaves_by_fqn(leaves: list[RpcLeaf]) -> list[RpcLeaf]:
    by_fqn: dict[str, RpcLeaf] = {}
    for leaf in leaves:
        by_fqn.setdefault(leaf.fqn, leaf)
    return list(by_fqn.values())


def choose_call_ids(leaves: list[RpcLeaf]) -> tuple[int, dict[str, int]]:
    unique = unique_leaves_by_fqn(leaves)
    if not unique:
        return 8, {}
    width, tags = choose_enum_tags([leaf.fqn for leaf in unique])
    return width, {leaf.fqn: tag for leaf, tag in zip(unique, tags, strict=True)}
