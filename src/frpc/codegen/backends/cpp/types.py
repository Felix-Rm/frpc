from frpc.codegen.backends.cpp.ns import cfg_sym
from frpc.codegen.backends.cpp.syms import builtin_alias_name, enum_variant, field_name, local_cpp_type, type_name
from frpc.codegen.writer import Writer
from frpc.config import CodeStyle
from frpc.ir.codec_plan import CodecUsage, collect_codec_usage
from frpc.ir.hashutil import format_enum_tag
from frpc.ir.model import AlternativeDef, EnumDef, Ir, StructDef


def emit_types_body(ir: Ir, config_ns: str, style: CodeStyle, usage: CodecUsage | None = None) -> str:
    if usage is None:
        usage = collect_codec_usage(ir)
    w = Writer.c_family()

    for prim in sorted(usage.primitives):
        w.line(f"using {builtin_alias_name(prim, style)} = {cfg_sym('types', f'{prim}_type', config_ns, style)};")

    named = False
    for name in ir.schema.type_order:
        if name not in usage.named:
            continue
        if not named:
            if w.text():
                w.line()
            named = True
        else:
            w.line()
        dt = ir.schema.data_types[name]
        cls = type_name(name, style)
        match dt:
            case StructDef(fields=fields):
                with w.block(f"struct {cls} {{", "};"):
                    for fname, ftype in fields:
                        w.line(f"{local_cpp_type(ftype, config_ns, style)} {field_name(fname, style)}{{}};")
            case EnumDef(variants=variants, tag_width=width):
                with w.block(
                    f"enum class {cls} : {builtin_alias_name(f'u{width}', style)} {{",
                    "};",
                ):
                    for variant, tag in zip(variants, dt.tags, strict=True):
                        w.line(f"{enum_variant(variant, style)} = {format_enum_tag(tag, width)},")
            case AlternativeDef(variants=variants):
                w.line(f"using {cls} = {cfg_sym('types', 'alternative_type', config_ns, style)}<")
                with w.indent():
                    for i, (_, vtype) in enumerate(variants):
                        comma = "," if i + 1 < len(variants) else ""
                        w.line(f"{local_cpp_type(vtype, config_ns, style)}{comma}")
                w.line(">;")

    return w.text()
