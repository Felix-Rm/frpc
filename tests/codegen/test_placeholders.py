import pytest

from frpc.codegen.placeholders import apply_placeholders, style_default_config, style_default_connector
from frpc.config import CodeStyle, IdentStyle

STYLE = CodeStyle(classes=IdentStyle.PASCAL, functions=IdentStyle.CAMEL, types=IdentStyle.PASCAL, members=IdentStyle.CAMEL, enums=IdentStyle.PASCAL)


def test_style_default_config_replaces_namespace_and_idents():
    text = "namespace ${namespace} { class ${cls::error_type}; ${typ::u16_type} n; }"
    assert style_default_config(text, namespace="frpc::config", style=STYLE) == "namespace frpc::config { class ErrorType; U16Type n; }"


def test_style_default_connector_qualifies_config_and_prefixes_glue():
    text = "${classname} ${cfg::cls::message_buffer_type} ${pfx::fn::attach} ${fn::prepare_message_buffer}"
    styled = style_default_connector(
        text,
        namespace="frpc::connector",
        classname="Connector",
        config_ns="frpc::config",
        style=STYLE,
        prefix="rpc",
    )
    assert styled == "Connector ::frpc::config::MessageBufferType rpcAttach prepareMessageBuffer"


def test_style_default_connector_replaces_correlation_parity():
    styled = style_default_connector(
        "parity ${correlation_parity}",
        namespace="",
        classname="Connector",
        config_ns="",
        style=STYLE,
        correlation_parity=1,
    )
    assert styled == "parity 1"


def test_placeholder_errors():
    with pytest.raises(ValueError, match="classname"):
        apply_placeholders("${classname}", STYLE, namespace="n")
    with pytest.raises(ValueError, match="config namespace"):
        apply_placeholders("${cfg::cls::error_type}", STYLE, namespace="n")
    with pytest.raises(ValueError, match="name prefix"):
        apply_placeholders("${pfx::fn::attach}", STYLE, namespace="n")
    with pytest.raises(ValueError, match="pfx only supports fn"):
        apply_placeholders("${pfx::cls::attach}", STYLE, namespace="n", prefix="frpc")
    with pytest.raises(ValueError, match="correlation_parity"):
        apply_placeholders("${correlation_parity}", STYLE, namespace="n")
