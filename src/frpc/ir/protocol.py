from dataclasses import dataclass

from frpc.ir.leaves import choose_call_ids, collect_pair_leaves, iter_leaves
from frpc.ir.model import Ir, RpcLeaf
from frpc.ir.typespec import VoidType


def call_timeout_ms(leaf: RpcLeaf) -> int:
    if leaf.oneway or leaf.timeout_ms is None:
        return 0
    return leaf.timeout_ms


def result_is_void(leaf: RpcLeaf) -> bool:
    return leaf.oneway or isinstance(leaf.returns, VoidType)


@dataclass(frozen=True, slots=True)
class OutboundSend:
    leaf: RpcLeaf
    call_id: int
    width: int
    timeout_ms: int


@dataclass(frozen=True, slots=True)
class OutboundReply:
    leaf: RpcLeaf


@dataclass(frozen=True, slots=True)
class InboundHandle:
    leaf: RpcLeaf
    call_id: int
    width: int


@dataclass(frozen=True, slots=True)
class OutboundProtocol:
    width: int
    ids: dict[str, int]
    sends: tuple[OutboundSend, ...]
    replies: tuple[OutboundReply, ...]
    dispatch: tuple[RpcLeaf, ...]


@dataclass(frozen=True, slots=True)
class InboundProtocol:
    width: int
    ids: dict[str, int]
    handles: tuple[InboundHandle, ...]
    dispatch: tuple[RpcLeaf, ...]


def build_outbound_protocol(ir: Ir) -> OutboundProtocol:
    width, ids = choose_call_ids(collect_pair_leaves(ir))
    leaves = iter_leaves(ir.call_tree.root)
    sends = tuple(OutboundSend(leaf, ids[leaf.fqn], width, call_timeout_ms(leaf)) for leaf in leaves)
    replies = tuple(OutboundReply(leaf) for leaf in leaves if not leaf.oneway)
    dispatch = tuple(leaf for leaf in leaves if not leaf.oneway)
    return OutboundProtocol(width, ids, sends, replies, dispatch)


def build_inbound_protocol(ir: Ir) -> InboundProtocol:
    width, ids = choose_call_ids(collect_pair_leaves(ir))
    leaves = iter_leaves(ir.handler_tree.root)
    handles = tuple(InboundHandle(leaf, ids[leaf.fqn], width) for leaf in leaves)
    return InboundProtocol(width, ids, handles, tuple(leaves))
