from dataclasses import dataclass

PRIMITIVES = frozenset(
    {
        "bool",
        "i8",
        "i16",
        "i32",
        "i64",
        "u8",
        "u16",
        "u32",
        "u64",
        "f32",
        "f64",
        "string",
        "bytes",
    }
)

MAP_KEYS = frozenset({"string", "bytes", "i8", "i16", "i32", "i64", "u8", "u16", "u32", "u64"})
SET_ELEMENTS = MAP_KEYS

VOID = "void"


@dataclass(frozen=True, slots=True)
class PrimitiveType:
    name: str


@dataclass(frozen=True, slots=True)
class NamedType:
    name: str


@dataclass(frozen=True, slots=True)
class VoidType:
    pass


@dataclass(frozen=True, slots=True)
class ListType:
    element: TypeExpr


@dataclass(frozen=True, slots=True)
class MapType:
    key: TypeExpr
    value: TypeExpr


@dataclass(frozen=True, slots=True)
class SetType:
    element: TypeExpr


type TypeExpr = PrimitiveType | NamedType | ListType | MapType | SetType | VoidType


class TypeParseError(ValueError):
    pass


def _split_top_level(inner: str, sep: str) -> list[str]:
    parts: list[str] = []
    depth = 0
    start = 0
    for i, ch in enumerate(inner):
        match ch:
            case "[":
                depth += 1
            case "]":
                depth -= 1
            case _ if ch == sep and depth == 0:
                parts.append(inner[start:i].strip())
                start = i + 1
    parts.append(inner[start:].strip())
    return parts


def parse_type(text: str, *, allow_void: bool = False) -> TypeExpr:
    s = text.strip()
    if not s:
        raise TypeParseError("empty type expression")

    if s == VOID:
        if not allow_void:
            raise TypeParseError("void is only allowed as a return type")
        return VoidType()

    if s.startswith("list[") and s.endswith("]"):
        inner = s[5:-1].strip()
        if not inner:
            raise TypeParseError("list[] requires an element type")
        return ListType(element=parse_type(inner, allow_void=False))

    if s.startswith("map[") and s.endswith("]"):
        inner = s[4:-1].strip()
        parts = _split_top_level(inner, ",")
        if len(parts) != 2:
            raise TypeParseError(f"map expects map[K, V], got {s!r}")
        key = parse_type(parts[0], allow_void=False)
        value = parse_type(parts[1], allow_void=False)
        if not isinstance(key, PrimitiveType) or key.name not in MAP_KEYS:
            raise TypeParseError(f"map key must be string, bytes, or integer builtin, got {parts[0]!r}")
        return MapType(key=key, value=value)

    if s.startswith("set[") and s.endswith("]"):
        inner = s[4:-1].strip()
        if not inner:
            raise TypeParseError("set[] requires an element type")
        element = parse_type(inner, allow_void=False)
        if not isinstance(element, PrimitiveType) or element.name not in SET_ELEMENTS:
            raise TypeParseError(f"set element must be string, bytes, or integer builtin, got {inner!r}")
        return SetType(element=element)

    if "[" in s or "]" in s:
        raise TypeParseError(f"invalid type expression: {s!r}")

    name = s.lower()
    if name in PRIMITIVES:
        return PrimitiveType(name=name)
    return NamedType(name=name)


def format_type(expr: TypeExpr) -> str:
    match expr:
        case VoidType():
            return VOID
        case PrimitiveType(name=n) | NamedType(name=n):
            return n
        case ListType(element=e):
            return f"list[{format_type(e)}]"
        case MapType(key=k, value=v):
            return f"map[{format_type(k)}, {format_type(v)}]"
        case SetType(element=e):
            return f"set[{format_type(e)}]"
        case _:
            raise TypeError(f"unknown type expr: {expr!r}")
