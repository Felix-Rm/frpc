from frpc.ir.protocol import build_inbound_protocol, build_outbound_protocol, call_timeout_ms, result_is_void
from frpc.ir.typespec import VoidType

from tests.conftest import DEMO_LEAF_FQNS, peer_ir


def test_timeout_and_void_helpers():
    ir = peer_ir()
    by_fqn = {leaf.fqn: leaf for leaf in ir.schema.leaves if leaf.from_participant == "client"}
    oneway = by_fqn["builtins.set_u16"]
    empty = by_fqn["builtins.empty"]
    echo = by_fqn["builtins.echo_u16"]
    assert call_timeout_ms(oneway) == 0
    assert call_timeout_ms(empty) == 1000
    assert result_is_void(oneway)
    assert result_is_void(empty)
    assert not result_is_void(echo)
    assert empty.returns == VoidType()


def test_outbound_protocol_splits_sends_and_replies():
    ir = peer_ir()
    proto = build_outbound_protocol(ir)
    send_fqns = [item.leaf.fqn for item in proto.sends]
    reply_fqns = [item.leaf.fqn for item in proto.replies]
    dispatch_fqns = [leaf.fqn for leaf in proto.dispatch]
    assert set(send_fqns) == DEMO_LEAF_FQNS
    assert "builtins.set_u16" in send_fqns
    assert "builtins.set_u16" not in reply_fqns
    assert "builtins.empty" in reply_fqns
    assert reply_fqns == dispatch_fqns
    assert all(item.width == proto.width for item in proto.sends)
    assert all(item.call_id == proto.ids[item.leaf.fqn] for item in proto.sends)
    assert proto.sends[0].timeout_ms == call_timeout_ms(proto.sends[0].leaf)


def test_inbound_protocol_handles_every_handler_leaf():
    ir = peer_ir()
    proto = build_inbound_protocol(ir)
    handle_fqns = [item.leaf.fqn for item in proto.handles]
    assert set(handle_fqns) == DEMO_LEAF_FQNS
    assert [leaf.fqn for leaf in proto.dispatch] == handle_fqns
    assert all(item.call_id == proto.ids[item.leaf.fqn] for item in proto.handles)


def test_call_ids_are_shared_across_directions():
    ir = peer_ir()
    outbound = build_outbound_protocol(ir)
    inbound = build_inbound_protocol(ir)
    assert outbound.ids == inbound.ids
    assert outbound.width == inbound.width
