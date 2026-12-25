from frpc.codegen.backends.cpp.codec import emit_codec_class
from frpc.codegen.backends.cpp.layout import GENERATED_BANNER, qualify_type_ns, with_banner, wrap_namespace
from frpc.codegen.backends.cpp.types import emit_types_body
from frpc.codegen.common import has_errors, write_text
from frpc.codegen.placeholders import style_default_config, style_default_connector
from frpc.config import CppEndpointConfig, Language
from frpc.ir.codec_plan import collect_codec_usage
from frpc.ir.model import Ir
from frpc.issue import Issue
from frpc.resources.config_sources import CONFIG_FILES, CONFIG_IMPL_FILES
from frpc.resources.connector_sources import CONNECTOR_FILES, CONNECTOR_IMPL_FILES, CONNECTOR_IPP_FILES, correlation_parity


def emit_config(endpoint: CppEndpointConfig) -> list[Issue]:
    assert endpoint.frpc_config.impl_header_path is not None
    assert endpoint.frpc_config.impl_import_path is not None
    source = CONFIG_FILES[Language.CPP].read_text(encoding="utf-8")
    source = source.replace(
        '#include "frpc_config.ipp"',
        f'#include "{endpoint.frpc_config.impl_import_path}"',
    )
    text = style_default_config(
        source,
        namespace=endpoint.frpc_config.namespace,
        style=endpoint.code_style,
    )
    issues = write_text(endpoint.frpc_config.header_path, with_banner(text))
    if has_errors(issues):
        return issues
    impl_src = CONFIG_IMPL_FILES[Language.CPP].read_text(encoding="utf-8")
    impl = style_default_config(
        impl_src,
        namespace=endpoint.frpc_config.namespace,
        style=endpoint.code_style,
    )
    issues.extend(write_text(endpoint.frpc_config.impl_header_path, with_banner(impl)))
    return issues


def emit_types(ir: Ir, endpoint: CppEndpointConfig) -> list[Issue]:
    config_ns = endpoint.frpc_config.namespace
    style = endpoint.code_style
    usage = collect_codec_usage(ir)
    body = emit_types_body(ir, config_ns, style, usage)
    content = f"""\
#pragma once
{GENERATED_BANNER}
#include "{endpoint.frpc_config.import_path}"

{wrap_namespace(endpoint.types.namespace, body)}
"""
    return write_text(endpoint.types.header_path, content)


def emit_connector(endpoint: CppEndpointConfig) -> list[Issue]:
    assert endpoint.connector.source_path is not None
    assert endpoint.connector.impl_header_path is not None
    assert endpoint.connector.impl_import_path is not None
    header_src = CONNECTOR_FILES[Language.CPP].read_text(encoding="utf-8")
    header = header_src.replace('#include "frpc_config.hpp"', f'#include "{endpoint.frpc_config.import_path}"')
    header = header.replace('#include "frpc_connector.ipp"', f'#include "{endpoint.connector.impl_import_path}"')
    header = style_default_connector(
        header,
        namespace=endpoint.connector.namespace,
        classname=endpoint.connector.classname,
        config_ns=endpoint.frpc_config.namespace,
        style=endpoint.code_style,
        prefix=endpoint.name_prefix,
        correlation_parity=correlation_parity(endpoint.self_participant, endpoint.remote_participant),
    )
    issues = write_text(endpoint.connector.header_path, with_banner(header))
    if has_errors(issues):
        return issues

    impl_src = CONNECTOR_IMPL_FILES[Language.CPP].read_text(encoding="utf-8")
    impl = impl_src.replace('#include "frpc_connector.hpp"', f'#include "{endpoint.connector.import_path}"')
    impl = style_default_connector(
        impl,
        namespace=endpoint.connector.namespace,
        classname=endpoint.connector.classname,
        config_ns=endpoint.frpc_config.namespace,
        style=endpoint.code_style,
        prefix=endpoint.name_prefix,
        correlation_parity=correlation_parity(endpoint.self_participant, endpoint.remote_participant),
    )
    issues.extend(write_text(endpoint.connector.source_path, with_banner(impl)))
    if has_errors(issues):
        return issues
    ipp_src = CONNECTOR_IPP_FILES[Language.CPP].read_text(encoding="utf-8")
    ipp = style_default_connector(
        ipp_src,
        namespace=endpoint.connector.namespace,
        classname=endpoint.connector.classname,
        config_ns=endpoint.frpc_config.namespace,
        style=endpoint.code_style,
        prefix=endpoint.name_prefix,
        correlation_parity=correlation_parity(endpoint.self_participant, endpoint.remote_participant),
    )
    issues.extend(write_text(endpoint.connector.impl_header_path, with_banner(ipp)))
    return issues


def emit_codec(ir: Ir, endpoint: CppEndpointConfig) -> list[Issue]:
    assert endpoint.codec.impl_header_path is not None
    assert endpoint.codec.impl_import_path is not None
    config_ns = endpoint.frpc_config.namespace
    types_ns = qualify_type_ns(endpoint.types.namespace)
    style = endpoint.code_style
    usage = collect_codec_usage(ir)
    codec_hdr, codec_impl = emit_codec_class(
        ir,
        endpoint.codec.classname,
        config_ns,
        types_ns,
        style,
        endpoint.name_prefix,
        usage,
    )
    header = f"""\
#pragma once
{GENERATED_BANNER}
#include "{endpoint.types.import_path}"
#include "{endpoint.connector.import_path}"

{wrap_namespace(endpoint.codec.namespace, codec_hdr)}
#include "{endpoint.codec.impl_import_path}"
"""
    issues = write_text(endpoint.codec.header_path, header)
    if has_errors(issues):
        return issues
    impl = f"""\
#pragma once
{GENERATED_BANNER}
{wrap_namespace(endpoint.codec.namespace, codec_impl)}
"""
    issues.extend(write_text(endpoint.codec.impl_header_path, impl))
    return issues
