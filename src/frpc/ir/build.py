from frpc.config import (
    ApiAlternative,
    ApiEnum,
    ApiLeaf,
    ApiNamespace,
    ApiStruct,
    ApiSurface,
)
from frpc.ir.hashutil import choose_enum_tags
from frpc.ir.model import (
    AlternativeDef,
    DataTypeDef,
    EnumDef,
    InterfaceTree,
    Ir,
    NamespaceNode,
    RpcLeaf,
    Schema,
    StructDef,
    TreeKind,
)
from frpc.ir.typespec import (
    ListType,
    MapType,
    NamedType,
    SetType,
    TypeExpr,
    TypeParseError,
    VoidType,
    parse_type,
)
from frpc.issue import Issue


class _Fail(Exception):
    def __init__(self, message: str):
        self.message = message


def _parse_field_type(raw: str, ctx: str, *, allow_void: bool = False) -> TypeExpr:
    try:
        return parse_type(raw, allow_void=allow_void)
    except TypeParseError as e:
        raise _Fail(f"{ctx}: {e}") from e


def _resolve_named_types(expr: TypeExpr, data_types: dict[str, DataTypeDef], ctx: str) -> None:
    match expr:
        case NamedType(name=n):
            if n not in data_types:
                raise _Fail(f"{ctx}: unknown type {n!r}")
        case ListType(element=e):
            _resolve_named_types(e, data_types, ctx)
        case MapType(key=k, value=v):
            _resolve_named_types(k, data_types, ctx)
            _resolve_named_types(v, data_types, ctx)
        case SetType(element=e):
            _resolve_named_types(e, data_types, ctx)
        case _:
            pass


def _type_refs(dt: DataTypeDef) -> list[str]:
    out: list[str] = []

    def walk(e: TypeExpr) -> None:
        match e:
            case NamedType(name=n):
                out.append(n)
            case ListType(element=el):
                walk(el)
            case MapType(key=k, value=v):
                walk(k)
                walk(v)
            case SetType(element=el):
                walk(el)

    match dt:
        case StructDef(fields=fields):
            for _, t in fields:
                walk(t)
        case AlternativeDef(variants=variants):
            for _, t in variants:
                walk(t)
        case EnumDef():
            pass
    return out


def _topo_order(data_types: dict[str, DataTypeDef]) -> list[str]:
    """Deps before dependents. Raises _Fail on cycles."""
    visiting: set[str] = set()
    done: set[str] = set()
    order: list[str] = []

    def dfs(name: str) -> None:
        if name in done:
            return
        if name in visiting:
            raise _Fail(f"cyclic data_types involving {name!r}")
        visiting.add(name)
        for dep in _type_refs(data_types[name]):
            if dep in data_types:
                dfs(dep)
        visiting.remove(name)
        done.add(name)
        order.append(name)

    for n in sorted(data_types):
        dfs(n)
    return order


def _lower_data_types(surface: ApiSurface) -> dict[str, DataTypeDef]:
    result: dict[str, DataTypeDef] = {}
    for name, dt in surface.data_types.items():
        match dt:
            case ApiStruct(fields=fields):
                parsed = [(n, _parse_field_type(t, f"data_types.{name}.{n}")) for n, t in fields]
                result[name] = StructDef(name=name, fields=parsed)
            case ApiEnum(variants=variants):
                try:
                    tag_width, tags = choose_enum_tags(list(variants))
                except ValueError as e:
                    raise _Fail(f"data_types.{name}: {e}") from e
                result[name] = EnumDef(
                    name=name,
                    variants=list(variants),
                    tag_width=tag_width,
                    tags=tags,
                )
            case ApiAlternative(variants=variants):
                parsed_v = [(n, _parse_field_type(t, f"data_types.{name}.{n}")) for n, t in variants]
                try:
                    tag_width, tags = choose_enum_tags([n for n, _ in variants])
                except ValueError as e:
                    raise _Fail(f"data_types.{name}: {e}") from e
                result[name] = AlternativeDef(
                    name=name,
                    variants=parsed_v,
                    tag_width=tag_width,
                    tags=tags,
                )
    return result


def _collect_leaves(
    entries: list,
    data_types: dict[str, DataTypeDef],
    ns_stack: list[str],
    leaves: list[RpcLeaf],
    fqns: set[str],
) -> None:
    for entry in entries:
        match entry:
            case ApiNamespace(name=ns, entries=nested):
                _collect_leaves(nested, data_types, [*ns_stack, ns], leaves, fqns)
            case ApiLeaf(
                name=name,
                from_participant=frm,
                to_participant=to,
                args=args_raw,
                returns=returns_raw,
                oneway=oneway,
                timeout_ms=timeout_ms,
            ):
                args: list[tuple[str, TypeExpr]] = []
                for an, at in args_raw:
                    expr = _parse_field_type(at, f"rpc {name} arg {an}")
                    _resolve_named_types(expr, data_types, f"rpc {name} arg {an}")
                    args.append((an, expr))

                returns: TypeExpr | None = None
                if not oneway:
                    assert returns_raw is not None
                    returns = _parse_field_type(returns_raw, f"rpc {name} returns", allow_void=True)
                    if not isinstance(returns, VoidType):
                        _resolve_named_types(returns, data_types, f"rpc {name} returns")

                fqn = ".".join([*ns_stack, name])
                key = f"{fqn}\0{frm}\0{to}"
                if key in fqns:
                    raise _Fail(f"duplicate rpc {fqn!r} from {frm!r} to {to!r}")
                fqns.add(key)
                leaves.append(
                    RpcLeaf(
                        name=name,
                        fqn=fqn,
                        from_participant=frm,
                        to_participant=to,
                        args=args,
                        returns=returns,
                        oneway=oneway,
                        timeout_ms=timeout_ms,
                    )
                )


def _insert_leaf(root: NamespaceNode, leaf: RpcLeaf) -> None:
    parts = leaf.fqn.split(".")
    node = root
    for seg in parts[:-1]:
        if seg not in node.children:
            node.children[seg] = NamespaceNode(name=seg)
        node = node.children[seg]
    node.leaves.append(leaf)


def _prune_empty(node: NamespaceNode) -> bool:
    keep: dict[str, NamespaceNode] = {}
    for name, child in node.children.items():
        if _prune_empty(child):
            keep[name] = child
    node.children = keep
    return bool(node.leaves or node.children)


def build_ir(surface: ApiSurface, self_participant: str, remote_participant: str) -> tuple[Ir | None, list[Issue]]:
    issues: list[Issue] = []
    self_p = self_participant.lower()
    remote_p = remote_participant.lower()
    known = surface.participants

    if self_p not in known:
        issues.append(Issue.error(f"self {self_p!r} is not a participant"))
    if remote_p not in known:
        issues.append(Issue.error(f"remote {remote_p!r} is not a participant"))
    if self_p == remote_p:
        issues.append(Issue.error("self and remote must differ"))
    if any(i.severity == Issue.Severity.ERROR for i in issues):
        return None, issues

    try:
        data_types = _lower_data_types(surface)
        for dt in data_types.values():
            if isinstance(dt, StructDef):
                for fname, ftype in dt.fields:
                    _resolve_named_types(ftype, data_types, f"data_types.{dt.name}.{fname}")
            elif isinstance(dt, AlternativeDef):
                for vname, vtype in dt.variants:
                    _resolve_named_types(vtype, data_types, f"data_types.{dt.name}.{vname}")
        type_order = _topo_order(data_types)

        leaves: list[RpcLeaf] = []
        _collect_leaves(surface.api, data_types, [], leaves, set())
    except _Fail as e:
        issues.append(Issue.error(e.message))
        return None, issues

    schema = Schema(
        version=surface.version,
        participants=set(surface.participants),
        data_types=data_types,
        type_order=type_order,
        leaves=leaves,
    )

    pair = {self_p, remote_p}
    call_root = NamespaceNode(name="")
    handler_root = NamespaceNode(name="")

    for leaf in schema.leaves:
        endpoints = {leaf.from_participant, leaf.to_participant}
        if endpoints != pair:
            continue
        if leaf.from_participant == self_p and leaf.to_participant == remote_p:
            _insert_leaf(call_root, leaf)
        elif leaf.from_participant == remote_p and leaf.to_participant == self_p:
            _insert_leaf(handler_root, leaf)

    _prune_empty(call_root)
    _prune_empty(handler_root)

    return Ir(
        schema=schema,
        self_participant=self_p,
        remote_participant=remote_p,
        call_tree=InterfaceTree(root=call_root, kind=TreeKind.CALL),
        handler_tree=InterfaceTree(root=handler_root, kind=TreeKind.HANDLER),
    ), issues
