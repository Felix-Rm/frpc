from frpc.config import ApiAlternative, ApiEnum, ApiLeaf, ApiNamespace, ApiStruct, ApiSurface
from frpc.ir.build import build_ir
from frpc.ir.codec_plan import collect_codec_usage
from frpc.ir.leaves import choose_call_ids, iter_leaves
from frpc.ir.model import AlternativeDef, EnumDef
from frpc.ir.typespec import PRIMITIVES, ListType, MapType, NamedType, PrimitiveType, VoidType

from tests.conftest import ALL_PRIMITIVES, DEMO_LEAF_FQNS, assert_no_errors, demo_surface, peer_ir


def test_build_demo_ir_leaves():
    ir = peer_ir()
    assert ir.schema.version == "1.0.0"
    assert ir.schema.participants == {"client", "server"}
    assert "struct_type" in ir.schema.data_types
    assert {leaf.fqn for leaf in ir.schema.leaves} == DEMO_LEAF_FQNS
    assert len(ir.schema.leaves) == 2 * len(DEMO_LEAF_FQNS)
    assert ir.schema.type_order.index("struct_type") < ir.schema.type_order.index("alternative")
    enum_type = ir.schema.data_types["enum_type"]
    assert isinstance(enum_type, EnumDef)
    assert enum_type.tag_width in (8, 16, 32)
    assert len(enum_type.tags) == len(enum_type.variants)
    assert len(set(enum_type.tags)) == len(enum_type.tags)
    assert all(tag < (1 << enum_type.tag_width) for tag in enum_type.tags)
    alternative = ir.schema.data_types["alternative"]
    assert isinstance(alternative, AlternativeDef)
    assert alternative.tag_width in (8, 16, 32)
    assert len(alternative.tags) == len(alternative.variants)
    assert len(set(alternative.tags)) == len(alternative.tags)
    usage = collect_codec_usage(ir)
    assert PRIMITIVES <= usage.primitives
    assert set(ALL_PRIMITIVES) <= usage.primitives
    assert {"struct_type", "enum_type", "alternative"} <= usage.named
    assert usage.lists
    assert usage.maps


def test_call_and_handler_trees():
    client = peer_ir("client", "server")
    assert {leaf.fqn for leaf in iter_leaves(client.call_tree.root)} == DEMO_LEAF_FQNS
    assert {leaf.fqn for leaf in iter_leaves(client.handler_tree.root)} == DEMO_LEAF_FQNS

    server = peer_ir("server", "client")
    assert {leaf.fqn for leaf in iter_leaves(server.call_tree.root)} == DEMO_LEAF_FQNS
    assert {leaf.fqn for leaf in iter_leaves(server.handler_tree.root)} == DEMO_LEAF_FQNS


def test_unknown_participant_errors():
    ir, issues = build_ir(demo_surface(), "client", "missing")
    assert ir is None
    assert any("participant" in i.message for i in issues)


def test_alternative_in_list_lowers():
    surface = ApiSurface(
        version="1.0.0",
        participants={"a", "b"},
        data_types={
            "r": ApiAlternative("r", [("ok", "i32"), ("err", "string")]),
        },
        api=[
            ApiLeaf("x", "a", "b", [("items", "list[r]")], "void", False, None),
        ],
    )
    ir, issues = build_ir(surface, "a", "b")
    assert ir is not None
    assert_no_errors(issues)


def test_cyclic_data_types_error():
    surface = ApiSurface(
        version="1.0.0",
        participants={"a", "b"},
        data_types={
            "left": ApiStruct("left", [("other", "right")]),
            "right": ApiStruct("right", [("other", "left")]),
        },
        api=[
            ApiLeaf("x", "a", "b", [("v", "left")], "void", False, None),
        ],
    )
    ir, issues = build_ir(surface, "a", "b")
    assert ir is None
    assert any("cyclic data_types" in i.message for i in issues)


def test_enum_hash_collision_errors(monkeypatch):
    import frpc.ir.hashutil as hashutil

    digests = {"ok": 0x11111111AAAAAAAA, "err": 0x22222222AAAAAAAA}
    monkeypatch.setattr(hashutil, "hash_name", lambda name: digests[name])
    surface = ApiSurface(
        version="1.0.0",
        participants={"a", "b"},
        data_types={"status": ApiEnum("status", ["ok", "err"])},
        api=[ApiLeaf("x", "a", "b", [("v", "status")], "void", False, None)],
    )
    ir, issues = build_ir(surface, "a", "b")
    assert ir is None
    assert any("hash collision" in i.message for i in issues)


def test_alternative_hash_collision_errors(monkeypatch):
    import frpc.ir.hashutil as hashutil

    digests = {"ok": 0x11111111AAAAAAAA, "err": 0x22222222AAAAAAAA}
    monkeypatch.setattr(hashutil, "hash_name", lambda name: digests[name])
    surface = ApiSurface(
        version="1.0.0",
        participants={"a", "b"},
        data_types={"r": ApiAlternative("r", [("ok", "i32"), ("err", "string")])},
        api=[ApiLeaf("x", "a", "b", [("v", "r")], "void", False, None)],
    )
    ir, issues = build_ir(surface, "a", "b")
    assert ir is None
    assert any("hash collision" in i.message for i in issues)


def test_demo_leaf_types_and_timeouts():
    ir = peer_ir()
    by_fqn = {leaf.fqn: leaf for leaf in ir.schema.leaves if leaf.from_participant == "client"}
    empty = by_fqn["builtins.empty"]
    assert empty.oneway is False
    assert empty.returns == VoidType()
    assert empty.timeout_ms == 1000
    set_u16 = by_fqn["builtins.set_u16"]
    assert set_u16.oneway is True
    assert set_u16.returns is None
    assert set_u16.args == [("value", PrimitiveType("u16"))]
    set_u16_reply = by_fqn["builtins.set_u16_reply"]
    assert set_u16_reply.oneway is False
    assert set_u16_reply.returns == VoidType()
    echo_u16 = by_fqn["builtins.echo_u16"]
    assert echo_u16.returns == PrimitiveType("u16")
    struct_type = by_fqn["user_defined.get_struct"]
    assert struct_type.returns == NamedType("struct_type")
    nested = by_fqn["user_defined.get_map_list_enum"]
    assert nested.returns == MapType(PrimitiveType("string"), ListType(NamedType("enum_type")))


def test_unknown_type_errors():
    surface = ApiSurface(
        version="1.0.0",
        participants={"a", "b"},
        data_types={},
        api=[ApiLeaf("x", "a", "b", [("v", "missing")], "void", False, None)],
    )
    ir, issues = build_ir(surface, "a", "b")
    assert ir is None
    assert issues == [issues[0]]
    assert "unknown type 'missing'" in issues[0].message


def test_void_argument_errors():
    surface = ApiSurface(
        version="1.0.0",
        participants={"a", "b"},
        data_types={},
        api=[ApiLeaf("x", "a", "b", [("v", "void")], "void", False, None)],
    )
    ir, issues = build_ir(surface, "a", "b")
    assert ir is None
    assert "void is only allowed as a return type" in issues[0].message


def test_duplicate_rpc_errors():
    surface = ApiSurface(
        version="1.0.0",
        participants={"a", "b"},
        data_types={},
        api=[
            ApiLeaf("x", "a", "b", [], "void", False, None),
            ApiLeaf("x", "a", "b", [], "i32", False, None),
        ],
    )
    ir, issues = build_ir(surface, "a", "b")
    assert ir is None
    assert "duplicate rpc 'x'" in issues[0].message


def test_self_and_remote_must_differ():
    ir, issues = build_ir(demo_surface(), "client", "client")
    assert ir is None
    assert any(i.message == "self and remote must differ" for i in issues)


def test_nested_namespace_builds_tree():
    surface = ApiSurface(
        version="1.0.0",
        participants={"a", "b"},
        data_types={},
        api=[
            ApiNamespace(
                "auth",
                [
                    ApiNamespace(
                        "session",
                        [ApiLeaf("login", "a", "b", [("user", "string")], "void", False, 25)],
                    )
                ],
            )
        ],
    )
    ir, issues = build_ir(surface, "a", "b")
    assert ir is not None
    assert_no_errors(issues)
    leaf = ir.schema.leaves[0]
    assert leaf.fqn == "auth.session.login"
    assert leaf.timeout_ms == 25
    assert "auth" in ir.call_tree.root.children
    assert "session" in ir.call_tree.root.children["auth"].children
    assert ir.call_tree.root.children["auth"].children["session"].leaves[0].name == "login"
    assert ir.handler_tree.root.children == {}


def test_third_participant_leaves_are_ignored():
    surface = ApiSurface(
        version="1.0.0",
        participants={"a", "b", "c"},
        data_types={},
        api=[
            ApiLeaf("ab", "a", "b", [], "void", False, None),
            ApiLeaf("ac", "a", "c", [], "void", False, None),
        ],
    )
    ir, issues = build_ir(surface, "a", "b")
    assert ir is not None
    assert_no_errors(issues)
    assert {leaf.fqn for leaf in ir.schema.leaves} == {"ab", "ac"}
    assert {leaf.fqn for leaf in iter_leaves(ir.call_tree.root)} == {"ab"}


def test_call_ids_are_unique_for_demo_leaves():
    ir = peer_ir()
    width, ids = choose_call_ids(ir.schema.leaves)
    assert width in (8, 16, 32)
    assert set(ids) == DEMO_LEAF_FQNS
    assert len(set(ids.values())) == len(ids)
    assert all(tag < (1 << width) for tag in ids.values())
