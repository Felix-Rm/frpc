from frpc.codegen.backends.cpp.api import emit_inbound_api, emit_outbound_api
from frpc.codegen.backends.cpp.files import emit_codec, emit_config, emit_connector, emit_types
from frpc.codegen.pipeline import emit_steps
from frpc.config import CppEndpointConfig
from frpc.ir.model import Ir
from frpc.issue import Issue


class Emitter:
    def emit(self, endpoint: CppEndpointConfig, ir: Ir) -> list[Issue]:
        return emit_steps(
            (
                lambda: self._emit_config(endpoint),
                lambda: emit_types(ir, endpoint),
                lambda: emit_connector(endpoint),
                lambda: self._emit_codec(endpoint, ir),
                lambda: emit_outbound_api(ir, endpoint),
                lambda: emit_inbound_api(ir, endpoint),
            )
        )

    def _emit_config(self, endpoint: CppEndpointConfig) -> list[Issue]:
        if endpoint.frpc_config.user_defined is False:
            return emit_config(endpoint)
        return []

    def _emit_codec(self, endpoint: CppEndpointConfig, ir: Ir) -> list[Issue]:
        if endpoint.codec.user_defined is False:
            return emit_codec(ir, endpoint)
        return []
