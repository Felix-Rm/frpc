from dataclasses import dataclass, field

from frpc.ir.leaves import choose_call_ids, collect_pair_leaves
from frpc.ir.model import AlternativeDef, EnumDef, Ir, StructDef
from frpc.ir.typespec import ListType, MapType, NamedType, PrimitiveType, SetType, TypeExpr, VoidType

INT_CODECS: tuple[tuple[int, str, bool], ...] = (
    (8, "i8", True),
    (16, "i16", True),
    (32, "i32", True),
    (64, "i64", True),
    (8, "u8", False),
    (16, "u16", False),
    (32, "u32", False),
    (64, "u64", False),
)

FLOAT_CODECS: tuple[tuple[str, int], ...] = (("f32", 32), ("f64", 64))


@dataclass(slots=True)
class CodecUsage:
    primitives: set[str] = field(default_factory=set)
    named: set[str] = field(default_factory=set)
    lists: set[ListType] = field(default_factory=set)
    maps: set[MapType] = field(default_factory=set)
    sets: set[SetType] = field(default_factory=set)


def collect_codec_usage(ir: Ir) -> CodecUsage:
    usage = CodecUsage()

    def walk(expr: TypeExpr) -> None:
        match expr:
            case VoidType():
                return
            case PrimitiveType(name=n):
                usage.primitives.add(n)
            case NamedType(name=n):
                if n in usage.named:
                    return
                usage.named.add(n)
                dt = ir.schema.data_types[n]
                match dt:
                    case StructDef(fields=fields):
                        for _, ftype in fields:
                            walk(ftype)
                    case EnumDef(tag_width=width):
                        usage.primitives.add(f"u{width}")
                    case AlternativeDef(variants=variants, tag_width=width):
                        usage.primitives.add(f"u{width}")
                        for _, vtype in variants:
                            walk(vtype)
            case ListType(element=e):
                usage.lists.add(expr)
                walk(e)
            case MapType(key=k, value=v):
                usage.maps.add(expr)
                walk(k)
                walk(v)
            case SetType(element=e):
                usage.sets.add(expr)
                walk(e)

    for leaf in collect_pair_leaves(ir):
        for _, arg_type in leaf.args:
            walk(arg_type)
        if leaf.returns is not None:
            walk(leaf.returns)

    if "f32" in usage.primitives:
        usage.primitives.add("u32")
    if "f64" in usage.primitives:
        usage.primitives.add("u64")
    usage.primitives.update({"u8", "u16"})
    call_id_width, _ = choose_call_ids(collect_pair_leaves(ir))
    usage.primitives.add(f"u{call_id_width}")
    return usage


def nesting_depth(expr: TypeExpr) -> int:
    match expr:
        case ListType(element=e):
            return 1 + nesting_depth(e)
        case MapType(key=k, value=v):
            return 1 + max(nesting_depth(k), nesting_depth(v))
        case SetType(element=e):
            return 1 + nesting_depth(e)
        case _:
            return 0


def type_key(expr: TypeExpr) -> str:
    match expr:
        case PrimitiveType(name=n) | NamedType(name=n):
            return n
        case ListType(element=e):
            return f"list_{type_key(e)}"
        case MapType(key=k, value=v):
            return f"map_{type_key(k)}_{type_key(v)}"
        case SetType(element=e):
            return f"set_{type_key(e)}"
        case _:
            return "unknown"


@dataclass(frozen=True, slots=True)
class PrimCodec:
    name: str


@dataclass(frozen=True, slots=True)
class IntCodec:
    width: int
    name: str
    signed: bool


@dataclass(frozen=True, slots=True)
class FloatCodec:
    name: str
    bits: int


@dataclass(frozen=True, slots=True)
class SizeCodec:
    pass


@dataclass(frozen=True, slots=True)
class BytesCodec:
    name: str


@dataclass(frozen=True, slots=True)
class ListCodec:
    expr: ListType


@dataclass(frozen=True, slots=True)
class MapCodec:
    expr: MapType


@dataclass(frozen=True, slots=True)
class SetCodec:
    expr: SetType


@dataclass(frozen=True, slots=True)
class StructCodec:
    name: str
    fields: tuple[tuple[str, TypeExpr], ...]


@dataclass(frozen=True, slots=True)
class EnumCodec:
    name: str
    variants: tuple[str, ...]
    tag_width: int
    tags: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class AlternativeCodec:
    name: str
    variants: tuple[tuple[str, TypeExpr], ...]
    tag_width: int
    tags: tuple[int, ...]


type CodecUnit = PrimCodec | IntCodec | FloatCodec | SizeCodec | BytesCodec | ListCodec | MapCodec | SetCodec | StructCodec | EnumCodec | AlternativeCodec


def build_codec_plan(ir: Ir, usage: CodecUsage | None = None) -> tuple[CodecUsage, tuple[CodecUnit, ...]]:
    if usage is None:
        usage = collect_codec_usage(ir)
    units: list[CodecUnit] = []
    if "bool" in usage.primitives:
        units.append(PrimCodec("bool"))
    for width, name, signed in INT_CODECS:
        if name in usage.primitives:
            units.append(IntCodec(width, name, signed))
    for name, bits in FLOAT_CODECS:
        if name in usage.primitives:
            units.append(FloatCodec(name, bits))
    units.append(SizeCodec())
    if "string" in usage.primitives:
        units.append(BytesCodec("string"))
    if "bytes" in usage.primitives:
        units.append(BytesCodec("bytes"))
    for list_ty in sorted(usage.lists, key=lambda e: (nesting_depth(e), type_key(e))):
        units.append(ListCodec(list_ty))
    for map_ty in sorted(usage.maps, key=lambda e: (nesting_depth(e), type_key(e))):
        units.append(MapCodec(map_ty))
    for set_ty in sorted(usage.sets, key=lambda e: (nesting_depth(e), type_key(e))):
        units.append(SetCodec(set_ty))
    for name in ir.schema.type_order:
        if name not in usage.named:
            continue
        dt = ir.schema.data_types[name]
        match dt:
            case StructDef(fields=fields):
                units.append(StructCodec(name, tuple(fields)))
            case EnumDef(variants=variants, tag_width=width, tags=tags):
                units.append(EnumCodec(name, tuple(variants), width, tuple(tags)))
            case AlternativeDef(variants=variants, tag_width=width, tags=tags):
                units.append(AlternativeCodec(name, tuple(variants), width, tuple(tags)))
    return usage, tuple(units)
