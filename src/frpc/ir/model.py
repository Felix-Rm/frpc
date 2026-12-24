from dataclasses import dataclass, field
from enum import StrEnum

from frpc.ir.typespec import TypeExpr


class TreeKind(StrEnum):
    CALL = "call"
    HANDLER = "handler"


@dataclass(slots=True)
class StructDef:
    name: str
    fields: list[tuple[str, TypeExpr]]


@dataclass(slots=True)
class EnumDef:
    name: str
    variants: list[str]
    tag_width: int
    tags: list[int]


@dataclass(slots=True)
class AlternativeDef:
    name: str
    variants: list[tuple[str, TypeExpr]]
    tag_width: int
    tags: list[int]


type DataTypeDef = StructDef | EnumDef | AlternativeDef


@dataclass(slots=True)
class RpcLeaf:
    name: str
    fqn: str
    from_participant: str
    to_participant: str
    args: list[tuple[str, TypeExpr]]
    returns: TypeExpr | None
    oneway: bool
    timeout_ms: int | None


@dataclass(slots=True)
class NamespaceNode:
    name: str
    children: dict[str, NamespaceNode] = field(default_factory=dict)
    leaves: list[RpcLeaf] = field(default_factory=list)


@dataclass(slots=True)
class InterfaceTree:
    root: NamespaceNode
    kind: TreeKind


@dataclass(slots=True)
class Schema:
    version: str
    participants: set[str]
    data_types: dict[str, DataTypeDef]
    type_order: list[str]
    leaves: list[RpcLeaf]


@dataclass(slots=True)
class Ir:
    schema: Schema
    self_participant: str
    remote_participant: str
    call_tree: InterfaceTree
    handler_tree: InterfaceTree
