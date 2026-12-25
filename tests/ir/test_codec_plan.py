from frpc.ir.codec_plan import (
    AlternativeCodec,
    BytesCodec,
    EnumCodec,
    FloatCodec,
    IntCodec,
    ListCodec,
    MapCodec,
    PrimCodec,
    SetCodec,
    SizeCodec,
    StructCodec,
    build_codec_plan,
    collect_codec_usage,
    nesting_depth,
    type_key,
)
from frpc.ir.typespec import ListType, MapType, NamedType, PrimitiveType, SetType

from tests.conftest import peer_ir


def test_codec_usage_includes_protocol_primitives():
    usage = collect_codec_usage(peer_ir())
    assert {"bool", "u8", "u16", "string"} <= usage.primitives
    assert {"struct_type", "enum_type", "alternative"} <= usage.named
    assert usage.lists
    assert usage.maps
    assert usage.sets


def test_codec_plan_keeps_frozen_method_order():
    ir = peer_ir()
    _, units = build_codec_plan(ir)
    kinds = [type(unit) for unit in units]
    assert kinds[0] is PrimCodec
    assert isinstance(units[0], PrimCodec) and units[0].name == "bool"

    int_names = [unit.name for unit in units if isinstance(unit, IntCodec)]
    assert int_names == [name for name in ("i8", "i16", "i32", "i64", "u8", "u16", "u32", "u64") if name in int_names]

    float_names = [unit.name for unit in units if isinstance(unit, FloatCodec)]
    assert float_names == [name for name in ("f32", "f64") if name in float_names]

    size_at = next(i for i, unit in enumerate(units) if isinstance(unit, SizeCodec))
    bytes_at = [i for i, unit in enumerate(units) if isinstance(unit, BytesCodec)]
    list_at = [i for i, unit in enumerate(units) if isinstance(unit, ListCodec)]
    map_at = [i for i, unit in enumerate(units) if isinstance(unit, MapCodec)]
    set_at = [i for i, unit in enumerate(units) if isinstance(unit, SetCodec)]
    named_at = [i for i, unit in enumerate(units) if isinstance(unit, StructCodec | EnumCodec | AlternativeCodec)]
    assert bytes_at[0] > size_at
    assert list_at[0] > bytes_at[-1]
    assert map_at[0] > list_at[-1]
    assert set_at[0] > map_at[-1]
    assert named_at[0] > set_at[-1]
    assert [unit.name for unit in units if isinstance(unit, StructCodec | EnumCodec | AlternativeCodec)] == [name for name in ir.schema.type_order if name in {"struct_type", "enum_type", "alternative"}]


def test_list_and_map_units_are_sorted_by_depth_then_key():
    _, units = build_codec_plan(peer_ir())
    lists = [unit.expr for unit in units if isinstance(unit, ListCodec)]
    maps = [unit.expr for unit in units if isinstance(unit, MapCodec)]
    sets = [unit.expr for unit in units if isinstance(unit, SetCodec)]
    assert lists == sorted(lists, key=lambda expr: (nesting_depth(expr), type_key(expr)))
    assert maps == sorted(maps, key=lambda expr: (nesting_depth(expr), type_key(expr)))
    assert sets == sorted(sets, key=lambda expr: (nesting_depth(expr), type_key(expr)))


def test_type_key_and_nesting_depth():
    nested = MapType(PrimitiveType("string"), ListType(NamedType("enum_type")))
    assert type_key(nested) == "map_string_list_enum_type"
    assert nesting_depth(nested) == 2
    assert nesting_depth(PrimitiveType("u16")) == 0
    assert type_key(SetType(PrimitiveType("string"))) == "set_string"
    assert nesting_depth(SetType(PrimitiveType("string"))) == 1
