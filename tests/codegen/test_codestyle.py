from frpc.codegen.codestyle import format_ident
from frpc.config import IdentStyle


def test_format_ident_styles():
    assert format_ident("get_u16", IdentStyle.SNAKE) == "get_u16"
    assert format_ident("get_u16", IdentStyle.CAMEL) == "getU16"
    assert format_ident("get_u16", IdentStyle.PASCAL) == "GetU16"
    assert format_ident("get_u16", IdentStyle.M_SNAKE) == "m_get_u16"
    assert format_ident("outbound-api", IdentStyle.PASCAL) == "OutboundApi"
    assert format_ident("user_defined", IdentStyle.CAMEL) == "userDefined"
