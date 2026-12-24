import pytest

from frpc.ir.typespec import (
    ListType,
    MapType,
    NamedType,
    PrimitiveType,
    TypeParseError,
    VoidType,
    format_type,
    parse_type,
)


def test_primitives():
    assert parse_type("i32") == PrimitiveType("i32")
    assert parse_type("string") == PrimitiveType("string")


def test_list_and_map():
    assert parse_type("list[i32]") == ListType(PrimitiveType("i32"))
    assert parse_type("map[string, token]") == MapType(PrimitiveType("string"), NamedType("token"))
    assert parse_type("list[map[u8, string]]") == ListType(MapType(PrimitiveType("u8"), PrimitiveType("string")))


def test_void_only_when_allowed():
    assert parse_type("void", allow_void=True) == VoidType()
    with pytest.raises(TypeParseError):
        parse_type("void")


def test_bad_map_key():
    with pytest.raises(TypeParseError):
        parse_type("map[token, i32]")


def test_format_roundtrip_shape():
    expr = parse_type("list[map[string, i64]]")
    assert format_type(expr) == "list[map[string, i64]]"


def test_named_type_lowercases():
    assert parse_type("Token") == NamedType("token")


def test_map_accepts_bytes_and_integer_keys():
    assert parse_type("map[bytes, string]") == MapType(PrimitiveType("bytes"), PrimitiveType("string"))
    assert parse_type("map[u16, list[i32]]") == MapType(PrimitiveType("u16"), ListType(PrimitiveType("i32")))


def test_rejects_malformed_containers():
    with pytest.raises(TypeParseError, match="empty type"):
        parse_type("  ")
    with pytest.raises(TypeParseError, match="list\\[\\] requires"):
        parse_type("list[]")
    with pytest.raises(TypeParseError, match="map expects"):
        parse_type("map[string]")
    with pytest.raises(TypeParseError, match="invalid type"):
        parse_type("list[i32")
    with pytest.raises(TypeParseError, match="void is only allowed"):
        parse_type("list[void]", allow_void=True)
