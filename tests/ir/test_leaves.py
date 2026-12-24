from frpc.ir.leaves import choose_call_ids, collect_pair_leaves, iter_leaves, leaf_path, unique_leaves_by_fqn
from frpc.ir.model import NamespaceNode, RpcLeaf
from frpc.ir.typespec import PrimitiveType, VoidType

from tests.conftest import DEMO_LEAF_FQNS, peer_ir


def _leaf(fqn: str) -> RpcLeaf:
    name = fqn.rsplit(".", 1)[-1]
    return RpcLeaf(name, fqn, "client", "server", [("value", PrimitiveType("u16"))], VoidType(), False, 1000)


def test_leaf_path_replaces_namespace_dots():
    assert leaf_path(_leaf("auth.session.login")) == "auth_session_login"


def test_iter_leaves_walks_nested_namespaces():
    login = _leaf("auth.session.login")
    logout = _leaf("auth.logout")
    ping = _leaf("ping")
    root = NamespaceNode(
        "",
        children={
            "auth": NamespaceNode(
                "auth",
                children={"session": NamespaceNode("session", leaves=[login])},
                leaves=[logout],
            )
        },
        leaves=[ping],
    )
    assert [leaf.fqn for leaf in iter_leaves(root)] == ["ping", "auth.logout", "auth.session.login"]


def test_collect_pair_leaves_includes_call_and_handler_trees():
    ir = peer_ir()
    leaves = collect_pair_leaves(ir)
    assert {leaf.fqn for leaf in leaves} == DEMO_LEAF_FQNS
    assert len(leaves) == 2 * len(DEMO_LEAF_FQNS)


def test_unique_leaves_by_fqn_keeps_first():
    first = _leaf("ping")
    second = RpcLeaf("ping", "ping", "server", "client", [], VoidType(), False, 1000)
    assert unique_leaves_by_fqn([first, second]) == [first]


def test_choose_call_ids_are_unique_and_fit_width():
    ir = peer_ir()
    width, ids = choose_call_ids(ir.schema.leaves)
    assert width in (8, 16, 32)
    assert set(ids) == DEMO_LEAF_FQNS
    assert len(set(ids.values())) == len(ids)
    assert all(tag < (1 << width) for tag in ids.values())


def test_choose_call_ids_empty():
    assert choose_call_ids([]) == (8, {})
