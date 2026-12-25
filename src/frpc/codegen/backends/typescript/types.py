from frpc.codegen.names import Names
from frpc.codegen.writer import Writer
from frpc.config import CodeStyle
from frpc.ir.codec_plan import collect_codec_usage
from frpc.ir.hashutil import format_enum_tag
from frpc.ir.model import AlternativeDef, EnumDef, Ir, StructDef
from frpc.ir.typespec import ListType, MapType, NamedType, PrimitiveType, SetType, TypeExpr


def ts_type(names: Names, expr: TypeExpr) -> str:
    match expr:
        case PrimitiveType(name=n):
            return names.builtin_alias(n)
        case NamedType(name=n):
            return names.named_type(n)
        case ListType(element=e):
            return f"{names.config_type('list_type')}<{ts_type(names, e)}>"
        case MapType(key=k, value=v):
            return f"{names.config_type('map_type')}<{ts_type(names, k)}, {ts_type(names, v)}>"
        case SetType(element=e):
            return f"{names.config_type('set_type')}<{ts_type(names, e)}>"
        case _:
            return "unknown"


def collect_ts_names(names: Names, expr: TypeExpr, builtins: set[str], containers: set[str], named: set[str]) -> None:
    match expr:
        case PrimitiveType(name=n):
            builtins.add(names.builtin_alias(n))
        case NamedType(name=n):
            named.add(names.named_type(n))
        case ListType(element=e):
            containers.add("list_type")
            collect_ts_names(names, e, builtins, containers, named)
        case MapType(key=k, value=v):
            containers.add("map_type")
            collect_ts_names(names, k, builtins, containers, named)
            collect_ts_names(names, v, builtins, containers, named)
        case SetType(element=e):
            containers.add("set_type")
            collect_ts_names(names, e, builtins, containers, named)
        case _:
            return


def named_type_names(names: Names, ir: Ir) -> list[str]:
    usage = collect_codec_usage(ir)
    return [names.named_type(n) for n in ir.schema.type_order if n in usage.named]


def emit_types(ir: Ir, *, config_import: str, style: CodeStyle) -> str:
    names = Names(style)
    usage = collect_codec_usage(ir)
    builtins: set[str] = set()
    containers: set[str] = set()
    named: set[str] = set()
    has_alternative = False
    for name in ir.schema.type_order:
        if name not in usage.named:
            continue
        dt = ir.schema.data_types[name]
        match dt:
            case StructDef(fields=fields):
                for _, ftype in fields:
                    collect_ts_names(names, ftype, builtins, containers, named)
            case AlternativeDef():
                has_alternative = True
            case _:
                pass
    config_names = [names.config_type(f"{prim}_type") for prim in sorted(usage.primitives)]
    if has_alternative:
        config_names.append(names.config_type("alternative_type"))
    config_names.extend(names.config_type(name) for name in sorted(containers))
    w = Writer.c_family()
    w.line("// DO NOT EDIT - frpc generated file")
    w.line()
    if config_names:
        w.line(f"import {{ {', '.join(config_names)} }} from '{config_import}';")
        w.line()
    for prim in sorted(usage.primitives):
        w.line(f"export type {names.builtin_alias(prim)} = {names.config_type(f'{prim}_type')};")
    if usage.primitives and usage.named:
        w.line()
    wrote_named = False
    for name in ir.schema.type_order:
        if name not in usage.named:
            continue
        if wrote_named:
            w.line()
        wrote_named = True
        dt = ir.schema.data_types[name]
        cls = names.named_type(name)
        match dt:
            case StructDef(fields=fields):
                w.line(f"export class {cls} {{")
                with w.indent():
                    for fname, ftype in fields:
                        w.line(f"{names.field(fname)}: {ts_type(names, ftype)};")
                    if fields:
                        params = ", ".join(f"{names.field(fname)}: {ts_type(names, ftype)}" for fname, ftype in fields)
                        with w.block(f"constructor({params}) {{", "}"):
                            for fname, _ in fields:
                                styled = names.field(fname)
                                w.line(f"this.{styled} = {styled};")
                w.line("}")
            case EnumDef(variants=variants, tags=tags):
                w.line(f"export enum {cls} {{")
                with w.indent():
                    for variant, tag in zip(variants, tags, strict=True):
                        w.line(f"{names.enum_variant(variant)} = {format_enum_tag(tag, dt.tag_width)},")
                w.line("}")
            case AlternativeDef(variants=variants):
                del variants
                w.line(f"export type {cls} = {names.config_type('alternative_type')};")
    w.line()
    return w.text()
