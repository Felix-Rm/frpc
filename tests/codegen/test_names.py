from frpc.codegen.names import Names
from frpc.config import CodeStyle, IdentStyle

CPP = CodeStyle(classes=IdentStyle.SNAKE, functions=IdentStyle.SNAKE, types=IdentStyle.SNAKE, members=IdentStyle.SNAKE, enums=IdentStyle.SNAKE)
PY = CodeStyle(classes=IdentStyle.PASCAL, functions=IdentStyle.SNAKE, types=IdentStyle.PASCAL, members=IdentStyle.SNAKE, enums=IdentStyle.PASCAL)
TS = CodeStyle(classes=IdentStyle.PASCAL, functions=IdentStyle.CAMEL, types=IdentStyle.PASCAL, members=IdentStyle.CAMEL, enums=IdentStyle.PASCAL)


def test_names_follow_each_style_axis():
    names = Names(PY)
    assert names.builtin_alias("u16") == "BuiltinU16"
    assert names.named_type("struct_type") == "StructType"
    assert names.field("set_u16") == "set_u16"
    assert names.class_name("outbound_api") == "OutboundApi"
    assert names.config_class("error_type") == "ErrorType"
    assert names.config_fn("make_error_ok") == "make_error_ok"
    assert names.enum_variant("alpha") == "Alpha"


def test_connector_prefix_applies_only_to_glue():
    cpp = Names(CPP)
    assert cpp.connector_fn("attach", "frpc") == "frpc_attach"
    assert cpp.connector_fn("on_package", "rpc") == "rpc_on_package"
    assert cpp.connector_fn("prepare_message_buffer", "frpc") == "prepare_message_buffer"
    ts = Names(TS)
    assert ts.connector_fn("attach", "frpc") == "frpcAttach"
    assert ts.private_fn("frpc", "internal_send_builtins_empty") == "_frpcInternalSendBuiltinsEmpty"
