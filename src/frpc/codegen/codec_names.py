from frpc.ir.typespec import ListType, MapType, NamedType, PrimitiveType, SetType, TypeExpr


def prefixed_type_key(expr: TypeExpr, prefix: str) -> str:
    match expr:
        case PrimitiveType(name=n) | NamedType(name=n):
            return f"{prefix}_{n}"
        case ListType(element=e):
            return f"{prefix}_list_{prefixed_type_key(e, prefix)}"
        case MapType(key=k, value=v):
            return f"{prefix}_map_{prefixed_type_key(k, prefix)}_{prefixed_type_key(v, prefix)}"
        case SetType(element=e):
            return f"{prefix}_set_{prefixed_type_key(e, prefix)}"
        case _:
            return f"{prefix}_unknown"


def method_name(op: str, name: str, prefix: str) -> str:
    if name.startswith(f"{prefix}_"):
        return f"{op}_{name}"
    return f"{op}_{prefix}_{name}"


def codec_method(op: str, expr_or_name: TypeExpr | str, prefix: str) -> str:
    key = expr_or_name if isinstance(expr_or_name, str) else prefixed_type_key(expr_or_name, prefix)
    return method_name(op, key, prefix)


def check_encode_call(expr: TypeExpr, classname: str, prefix: str, buf: str, span: str, value: str) -> str:
    return f"{classname}.{codec_method('check_encode', expr, prefix)}({buf}, {span}, {value})"


def encode_call(expr: TypeExpr, classname: str, prefix: str, span: str, value: str) -> str:
    return f"{classname}.{codec_method('encode', expr, prefix)}({span}, {value})"


def check_decode_call(expr: TypeExpr, classname: str, prefix: str, span: str) -> str:
    return f"{classname}.{codec_method('check_decode', expr, prefix)}({span})"


def decode_call(expr: TypeExpr, classname: str, prefix: str, span: str) -> str:
    return f"{classname}.{codec_method('decode', expr, prefix)}({span})"


def check_encode_prim(name: str, classname: str, prefix: str, buf: str, span: str, value: str) -> str:
    return f"{classname}.{codec_method('check_encode', name, prefix)}({buf}, {span}, {value})"


def encode_prim(name: str, classname: str, prefix: str, span: str, value: str) -> str:
    return f"{classname}.{codec_method('encode', name, prefix)}({span}, {value})"


def check_decode_prim(name: str, classname: str, prefix: str, span: str) -> str:
    return f"{classname}.{codec_method('check_decode', name, prefix)}({span})"


def decode_prim(name: str, classname: str, prefix: str, span: str) -> str:
    return f"{classname}.{codec_method('decode', name, prefix)}({span})"
