from frpc.codegen.backends.typescript.api import emit_inbound_api, emit_outbound_api
from frpc.codegen.backends.typescript.codec import emit_codec
from frpc.codegen.backends.typescript.types import emit_types
from frpc.codegen.common import write_text
from frpc.codegen.pipeline import emit_steps
from frpc.config import Language, TypescriptEndpointConfig
from frpc.ir.model import Ir
from frpc.issue import Issue
from frpc.resources.config_sources import copy_config_resource
from frpc.resources.connector_sources import copy_connector_resource


class Emitter:
    def emit(self, endpoint: TypescriptEndpointConfig, ir: Ir) -> list[Issue]:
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

    def _emit_config(self, endpoint: TypescriptEndpointConfig) -> list[Issue]:
        if endpoint.frpc_config.user_defined is False:
            return copy_config_resource(Language.TYPESCRIPT, endpoint.frpc_config.path, style=endpoint.code_style)
        return []

    def _emit_connector(self, endpoint: TypescriptEndpointConfig) -> list[Issue]:
        return copy_connector_resource(
            Language.TYPESCRIPT,
            endpoint.connector.path,
            config_import=endpoint.frpc_config.import_path,
            name_prefix=endpoint.name_prefix,
            classname=endpoint.connector.classname,
            style=endpoint.code_style,
            self_participant=endpoint.self_participant,
            remote_participant=endpoint.remote_participant,
        )

    def _emit_types(self, endpoint: TypescriptEndpointConfig, ir: Ir) -> list[Issue]:
        return write_text(endpoint.types.path, emit_types(ir, config_import=endpoint.frpc_config.import_path, style=endpoint.code_style))

    def _emit_codec(self, endpoint: TypescriptEndpointConfig, ir: Ir) -> list[Issue]:
        if endpoint.codec.user_defined is False:
            return write_text(
                endpoint.codec.path,
                emit_codec(
                    ir,
                    classname=endpoint.codec.classname,
                    config_import=endpoint.frpc_config.import_path,
                    types_import=endpoint.types.import_path,
                    name_prefix=endpoint.name_prefix,
                    style=endpoint.code_style,
                ),
            )
        return []

    def _emit_outbound(self, endpoint: TypescriptEndpointConfig, ir: Ir) -> list[Issue]:
        return emit_outbound_api(
            ir,
            endpoint.outbound_api.path,
            classname=endpoint.outbound_api.classname,
            connector_import=endpoint.connector.import_path,
            codec_import=endpoint.codec.import_path,
            codec_classname=endpoint.codec.classname,
            types_import=endpoint.types.import_path,
            config_import=endpoint.frpc_config.import_path,
            name_prefix=endpoint.name_prefix,
            style=endpoint.code_style,
        )

    def _emit_inbound(self, endpoint: TypescriptEndpointConfig, ir: Ir) -> list[Issue]:
        return emit_inbound_api(
            ir,
            endpoint.inbound_api.path,
            classname=endpoint.inbound_api.classname,
            connector_import=endpoint.connector.import_path,
            codec_import=endpoint.codec.import_path,
            codec_classname=endpoint.codec.classname,
            types_import=endpoint.types.import_path,
            config_import=endpoint.frpc_config.import_path,
            name_prefix=endpoint.name_prefix,
            style=endpoint.code_style,
        )
