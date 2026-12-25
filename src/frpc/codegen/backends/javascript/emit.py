from dataclasses import dataclass, field
from pathlib import Path

from frpc.codegen.backends.javascript.tsc import compile_typescript_project
from frpc.codegen.backends.typescript.api import render_inbound_api, render_outbound_api
from frpc.codegen.backends.typescript.codec import emit_codec
from frpc.codegen.backends.typescript.types import emit_types
from frpc.codegen.common import has_errors
from frpc.codegen.placeholders import style_default_config, style_default_connector
from frpc.config import JavascriptEndpointConfig, Language
from frpc.ir.model import Ir
from frpc.issue import Issue
from frpc.resources.config_sources import CONFIG_FILES
from frpc.resources.connector_sources import CONNECTOR_FILES, correlation_parity

WARNING = "// DO NOT EDIT - frpc generated file\n\n"


def _ts_name(js_name: str) -> str:
    return js_name[:-3] + ".ts" if js_name.endswith(".js") else f"{js_name}.ts"


@dataclass(slots=True)
class JsProject:
    files: dict[str, str] = field(default_factory=dict)
    outputs: dict[str, Path] = field(default_factory=dict)

    def add(self, dest: Path, source: str) -> None:
        name = _ts_name(dest.name)
        self.files[name] = source
        self.outputs[name.replace(".ts", ".js")] = dest


def _collect_project(endpoint: JavascriptEndpointConfig, ir: Ir) -> JsProject:
    project = JsProject()
    if endpoint.frpc_config.user_defined is False:
        project.add(
            endpoint.frpc_config.path,
            WARNING + style_default_config(CONFIG_FILES[Language.TYPESCRIPT].read_text(encoding="utf-8"), namespace="", style=endpoint.code_style),
        )
    project.add(
        endpoint.connector.path,
        WARNING
        + style_default_connector(
            CONNECTOR_FILES[Language.TYPESCRIPT].read_text(encoding="utf-8").replace('"./frpc-config.js"', f'"{endpoint.frpc_config.import_path}"'),
            namespace="",
            classname=endpoint.connector.classname,
            config_ns="",
            style=endpoint.code_style,
            prefix=endpoint.name_prefix,
            correlation_parity=correlation_parity(endpoint.self_participant, endpoint.remote_participant),
        ),
    )
    project.add(endpoint.types.path, emit_types(ir, config_import=endpoint.frpc_config.import_path, style=endpoint.code_style))
    if endpoint.codec.user_defined is False:
        project.add(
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
    api_kwargs = {
        "connector_import": endpoint.connector.import_path,
        "codec_import": endpoint.codec.import_path,
        "codec_classname": endpoint.codec.classname,
        "types_import": endpoint.types.import_path,
        "config_import": endpoint.frpc_config.import_path,
        "name_prefix": endpoint.name_prefix,
        "style": endpoint.code_style,
    }
    project.add(endpoint.outbound_api.path, render_outbound_api(ir, classname=endpoint.outbound_api.classname, **api_kwargs))
    project.add(endpoint.inbound_api.path, render_inbound_api(ir, classname=endpoint.inbound_api.classname, **api_kwargs))
    return project


def _relocate_outputs(project: JsProject, out_dir: Path) -> list[Issue]:
    for js_name, dest in project.outputs.items():
        produced = out_dir / js_name
        if produced != dest and produced.is_file():
            dest.write_text(produced.read_text(encoding="utf-8"), encoding="utf-8")
        if not dest.is_file():
            return [Issue.error(f"missing javascript output {dest}")]
    return []


class Emitter:
    def emit(self, endpoint: JavascriptEndpointConfig, ir: Ir) -> list[Issue]:
        project = _collect_project(endpoint, ir)
        parents = {path.parent for path in project.outputs.values()}
        if len(parents) != 1:
            return [Issue.error("javascript outputs must share one directory")]
        out_dir = next(iter(parents))
        issues = compile_typescript_project(project.files, out_dir)
        if has_errors(issues):
            return issues
        return _relocate_outputs(project, out_dir)
