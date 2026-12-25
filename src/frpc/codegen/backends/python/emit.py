from frpc.codegen.backends.python.api import emit_inbound_api, emit_outbound_api
from frpc.codegen.backends.python.codec import emit_codec
from frpc.codegen.backends.python.imports import relative_python_import
from frpc.codegen.backends.python.types import emit_types
from frpc.codegen.common import write_text
from frpc.codegen.pipeline import emit_steps
from frpc.config import Language, PythonEndpointConfig
from frpc.ir.model import Ir
from frpc.issue import Issue
from frpc.resources.config_sources import copy_config_resource
from frpc.resources.connector_sources import copy_connector_resource


class Emitter:
    def emit(self, endpoint: PythonEndpointConfig, ir: Ir) -> list[Issue]:
        return emit_steps(
            (
                lambda: self._emit_config(endpoint),
                lambda: self._emit_connector(endpoint),
                lambda: self._emit_types(endpoint, ir),
                lambda: self._emit_codec(endpoint, ir),
                lambda: self._emit_outbound(endpoint, ir),
                lambda: self._emit_inbound(endpoint, ir),
            )
        )

    def _emit_config(self, endpoint: PythonEndpointConfig) -> list[Issue]:
        if endpoint.frpc_config.user_defined is False:
            return copy_config_resource(Language.PYTHON, endpoint.frpc_config.path, style=endpoint.code_style)
        return []

    def _emit_connector(self, endpoint: PythonEndpointConfig) -> list[Issue]:
        return copy_connector_resource(
            Language.PYTHON,
            endpoint.connector.path,
            config_import=relative_python_import(endpoint.connector.path, endpoint.frpc_config.path),
            name_prefix=endpoint.name_prefix,
            classname=endpoint.connector.classname,
            style=endpoint.code_style,
            self_participant=endpoint.self_participant,
            remote_participant=endpoint.remote_participant,
        )

    def _emit_types(self, endpoint: PythonEndpointConfig, ir: Ir) -> list[Issue]:
        return write_text(
            endpoint.types.path,
            emit_types(ir, config_import=relative_python_import(endpoint.types.path, endpoint.frpc_config.path), style=endpoint.code_style),
        )

    def _emit_codec(self, endpoint: PythonEndpointConfig, ir: Ir) -> list[Issue]:
        if endpoint.codec.user_defined is False:
            return write_text(
                endpoint.codec.path,
                emit_codec(
                    ir,
                    classname=endpoint.codec.classname,
                    config_import=relative_python_import(endpoint.codec.path, endpoint.frpc_config.path),
                    types_import=relative_python_import(endpoint.codec.path, endpoint.types.path),
                    name_prefix=endpoint.name_prefix,
                    style=endpoint.code_style,
                ),
            )
        return []

    def _emit_outbound(self, endpoint: PythonEndpointConfig, ir: Ir) -> list[Issue]:
        return emit_outbound_api(
            ir,
            endpoint.outbound_api.path,
            classname=endpoint.outbound_api.classname,
            codec_import=relative_python_import(endpoint.outbound_api.path, endpoint.codec.path),
            codec_classname=endpoint.codec.classname,
            types_import=relative_python_import(endpoint.outbound_api.path, endpoint.types.path),
            config_import=relative_python_import(endpoint.outbound_api.path, endpoint.frpc_config.path),
            connector_import=relative_python_import(endpoint.outbound_api.path, endpoint.connector.path),
            name_prefix=endpoint.name_prefix,
            style=endpoint.code_style,
        )

    def _emit_inbound(self, endpoint: PythonEndpointConfig, ir: Ir) -> list[Issue]:
        return emit_inbound_api(
            ir,
            endpoint.inbound_api.path,
            classname=endpoint.inbound_api.classname,
            codec_import=relative_python_import(endpoint.inbound_api.path, endpoint.codec.path),
            codec_classname=endpoint.codec.classname,
            types_import=relative_python_import(endpoint.inbound_api.path, endpoint.types.path),
            config_import=relative_python_import(endpoint.inbound_api.path, endpoint.frpc_config.path),
            connector_import=relative_python_import(endpoint.inbound_api.path, endpoint.connector.path),
            name_prefix=endpoint.name_prefix,
            style=endpoint.code_style,
        )
