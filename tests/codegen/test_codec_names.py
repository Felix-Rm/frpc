from frpc.codegen.codec_names import (
    check_decode_call,
    check_encode_call,
    codec_method,
    decode_call,
    encode_call,
    method_name,
    prefixed_type_key,
)
from frpc.ir.typespec import ListType, MapType, NamedType, PrimitiveType, SetType


def test_prefixed_type_key_nests_containers():
    expr = MapType(PrimitiveType("string"), ListType(NamedType("enum_type")))
    assert prefixed_type_key(expr, "frpc") == "frpc_map_frpc_string_frpc_list_frpc_enum_type"
    assert prefixed_type_key(PrimitiveType("u16"), "rpc") == "rpc_u16"
    assert prefixed_type_key(SetType(PrimitiveType("string")), "frpc") == "frpc_set_frpc_string"


def test_method_name_does_not_double_prefix():
    assert method_name("encode", "u16", "frpc") == "encode_frpc_u16"
    assert method_name("encode", "frpc_u16", "frpc") == "encode_frpc_u16"
    assert codec_method("check_encode", ListType(PrimitiveType("string")), "frpc") == "check_encode_frpc_list_frpc_string"


def test_codec_call_builders():
    expr = PrimitiveType("u16")
    assert check_encode_call(expr, "Codec", "frpc", "buf", "span", "value") == "Codec.check_encode_frpc_u16(buf, span, value)"
    assert encode_call(expr, "Codec", "frpc", "span", "value") == "Codec.encode_frpc_u16(span, value)"
    assert check_decode_call(expr, "Codec", "frpc", "span") == "Codec.check_decode_frpc_u16(span)"
    assert decode_call(expr, "Codec", "frpc", "span") == "Codec.decode_frpc_u16(span)"
