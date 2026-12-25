import shutil
from pathlib import Path
from typing import Any, Protocol

import pytest

from frpc.codegen.codestyle import format_ident
from frpc.config import (
    DEFAULT_NAME_PREFIX,
    ApiAlternative,
    ApiEntry,
    ApiEnum,
    ApiLeaf,
    ApiNamespace,
    ApiStruct,
    ApiSurface,
    CodeStyle,
    CppEndpointConfig,
    EndpointConfig,
    FileEntry,
    IdentStyle,
    JavascriptEndpointConfig,
    PythonEndpointConfig,
    TypescriptEndpointConfig,
    UserFileEntry,
)
from frpc.issue import Issue
from frpc.ir.build import build_ir
from frpc.ir.model import Ir
from frpc.ir.typespec import PRIMITIVES

TESTS = Path(__file__).resolve().parent
RESOURCES = TESTS / "resources"
OUTPUT = TESTS / ".output"

ALL_PRIMITIVES = tuple(sorted(PRIMITIVES))

CPP_STYLE = CodeStyle(classes=IdentStyle.SNAKE, functions=IdentStyle.SNAKE, types=IdentStyle.SNAKE, members=IdentStyle.SNAKE, enums=IdentStyle.SNAKE)
PYTHON_STYLE = CodeStyle(classes=IdentStyle.PASCAL, functions=IdentStyle.SNAKE, types=IdentStyle.PASCAL, members=IdentStyle.SNAKE, enums=IdentStyle.PASCAL)
SCRIPT_STYLE = CodeStyle(classes=IdentStyle.PASCAL, functions=IdentStyle.CAMEL, types=IdentStyle.PASCAL, members=IdentStyle.CAMEL, enums=IdentStyle.PASCAL)

USER_TYPES = (
    ("struct", "struct_type"),
    ("enum", "enum_type"),
    ("alternative", "alternative"),
    ("list", "list[string]"),
    ("list_struct", "list[struct_type]"),
    ("map", "map[string, i32]"),
    ("map_list_enum", "map[string, list[enum_type]]"),
    ("set", "set[string]"),
)


def _type_calls(namespace: str, key: str) -> list[str]:
    return [f"{namespace}.set_{key}", f"{namespace}.set_{key}_reply", f"{namespace}.get_{key}", f"{namespace}.echo_{key}"]


DEMO_LEAF_FQNS = frozenset(
    {
        "builtins.empty",
        *[name for prim in ALL_PRIMITIVES for name in _type_calls("builtins", prim)],
        *[name for key, _type_name in USER_TYPES for name in _type_calls("user_defined", key)],
    }
)


class EmitterLike(Protocol):
    def emit(self, endpoint: Any, ir: Ir) -> list[Issue]: ...


def _both_ways(name: str, args: list[tuple[str, str]], returns: str | None, oneway: bool, timeout: int | None) -> list[ApiLeaf]:
    return [
        ApiLeaf(name, "client", "server", args, returns, oneway, timeout),
        ApiLeaf(name, "server", "client", args, returns, oneway, timeout),
    ]


def _type_api(key: str, type_name: str) -> list[ApiEntry]:
    return [
        *_both_ways(f"set_{key}", [("value", type_name)], None, True, None),
        *_both_ways(f"set_{key}_reply", [("value", type_name)], "void", False, 1000),
        *_both_ways(f"get_{key}", [], type_name, False, 1000),
        *_both_ways(f"echo_{key}", [("value", type_name)], type_name, False, 1000),
    ]


def demo_surface() -> ApiSurface:
    builtins_api: list[ApiEntry] = [*_both_ways("empty", [], "void", False, 1000)]
    for prim in ALL_PRIMITIVES:
        builtins_api.extend(_type_api(prim, prim))

    user_api: list[ApiEntry] = []
    for key, type_name in USER_TYPES:
        user_api.extend(_type_api(key, type_name))

    return ApiSurface(
        version="1.0.0",
        participants={"client", "server"},
        data_types={
            "struct_type": ApiStruct("struct_type", [("text", "string"), ("number", "i64")]),
            "enum_type": ApiEnum("enum_type", ["alpha", "beta", "gamma"]),
            "alternative": ApiAlternative("alternative", [("item", "struct_type"), ("text", "string")]),
        },
        api=[
            ApiNamespace("builtins", builtins_api),
            ApiNamespace("user_defined", user_api),
        ],
    )


def assert_no_errors(issues: list[Issue]) -> None:
    assert not any(issue.severity == Issue.Severity.ERROR for issue in issues), issues


def peer_ir(self_participant: str = "client", remote_participant: str = "server") -> Ir:
    ir, issues = build_ir(demo_surface(), self_participant, remote_participant)
    assert_no_errors(issues)
    assert ir is not None
    return ir


@pytest.fixture
def demo_ir() -> Ir:
    return peer_ir()


def prepare_output(name: str) -> Path:
    path = OUTPUT / name
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True)
    return path


RUNTIME_FILES = {
    "cpp": ("CMakeLists.txt", "loopback.cpp", "client_handlers.hpp", "server_handlers.hpp"),
    "py": ("loopback.py", "client_handlers.py", "server_handlers.py"),
    "ts": ("package.json", "loopback.ts", "client_handlers.ts", "server_handlers.ts"),
    "js": ("package.json", "loopback.mjs", "client_handlers.mjs", "server_handlers.mjs"),
}


def copy_runtime(language: str, dest: Path) -> None:
    source = RESOURCES / "runtime" / language
    for name in RUNTIME_FILES[language]:
        shutil.copy(source / name, dest / name)


def styled_class(name: str, style: CodeStyle) -> str:
    return format_ident(name, style.classes)


def cpp_endpoint(
    out: Path,
    *,
    style: CodeStyle = CPP_STYLE,
    self_participant: str = "client",
    remote_participant: str = "server",
    file_prefix: str = "",
    namespace_root: str = "frpc",
    connector_classname: str | None = None,
    connector_namespace: str | None = None,
    config_namespace: str | None = None,
    name_prefix: str = DEFAULT_NAME_PREFIX,
) -> CppEndpointConfig:
    def entry(role: str, namespace: str, *, source: bool, impl: bool, classname: str | None = None) -> CppEndpointConfig.FileEntry:
        stem = f"{file_prefix}{role}"
        return CppEndpointConfig.FileEntry(
            classname or styled_class(role, style),
            f"{stem}.hpp",
            out / f"{stem}.hpp",
            out / f"{stem}.cpp" if source else None,
            namespace,
            out / f"{stem}.ipp" if impl else None,
            f"{stem}.ipp" if impl else None,
        )

    def user_entry(role: str, namespace: str, classname: str | None = None) -> CppEndpointConfig.UserFileEntry:
        stem = f"{file_prefix}{role}"
        return CppEndpointConfig.UserFileEntry(
            classname or styled_class(role, style),
            f"{stem}.hpp",
            out / f"{stem}.hpp",
            None,
            False,
            namespace,
            out / f"{stem}.ipp",
            f"{stem}.ipp",
        )

    return CppEndpointConfig(
        source_path=out / f"{file_prefix}endpoint.yml",
        api=out / "surface.yaml",
        self_participant=self_participant,
        remote_participant=remote_participant,
        code_style=style,
        name_prefix=name_prefix,
        outbound_api=entry("outbound_api", f"{namespace_root}::outbound", source=True, impl=True),
        inbound_api=entry("inbound_api", f"{namespace_root}::inbound", source=True, impl=True),
        connector=entry("connector", connector_namespace or f"{namespace_root}::connector", source=True, impl=True, classname=connector_classname),
        codec=user_entry("codec", f"{namespace_root}::codec"),
        types=entry("types", f"{namespace_root}::types", source=False, impl=False),
        frpc_config=user_entry("config", config_namespace or f"{namespace_root}::config"),
    )


def file_entry(out: Path, classname: str, import_path: str, rel: str) -> FileEntry:
    return FileEntry(classname, import_path, out / rel)


def user_file_entry(out: Path, classname: str, import_path: str, rel: str, *, user_defined: bool = False) -> UserFileEntry:
    return UserFileEntry(classname, import_path, out / rel, user_defined)


def python_endpoint(
    out: Path,
    *,
    style: CodeStyle = PYTHON_STYLE,
    self_participant: str = "client",
    remote_participant: str = "server",
    file_prefix: str = "",
    module_prefix: str = "generated.",
    name_prefix: str = DEFAULT_NAME_PREFIX,
) -> PythonEndpointConfig:
    def stem(role: str) -> str:
        return f"{file_prefix}{role}"

    return PythonEndpointConfig(
        source_path=out / f"{file_prefix}endpoint.yml",
        api=out / "surface.yaml",
        self_participant=self_participant,
        remote_participant=remote_participant,
        code_style=style,
        name_prefix=name_prefix,
        outbound_api=file_entry(out, styled_class("outbound_api", style), f"{module_prefix}{stem('outbound_api')}", f"{stem('outbound_api')}.py"),
        inbound_api=file_entry(out, styled_class("inbound_api", style), f"{module_prefix}{stem('inbound_api')}", f"{stem('inbound_api')}.py"),
        connector=file_entry(out, styled_class("connector", style), f"{module_prefix}{stem('connector')}", f"{stem('connector')}.py"),
        codec=user_file_entry(out, styled_class("codec", style), f"{module_prefix}{stem('codec')}", f"{stem('codec')}.py"),
        types=file_entry(out, styled_class("types", style), f"{module_prefix}{stem('types')}", f"{stem('types')}.py"),
        frpc_config=user_file_entry(out, styled_class("frpc_config", style), f"{module_prefix}{stem('config')}", f"{stem('config')}.py"),
    )


def _script_endpoint(
    config_type: type[TypescriptEndpointConfig] | type[JavascriptEndpointConfig],
    out: Path,
    suffix: str,
    *,
    style: CodeStyle,
    self_participant: str,
    remote_participant: str,
    file_prefix: str,
    dashed: bool,
    name_prefix: str,
) -> TypescriptEndpointConfig | JavascriptEndpointConfig:
    def stem(role: str) -> str:
        name = role.replace("_", "-") if dashed else role
        return f"{file_prefix}{name}"

    connector = stem("connector")
    return config_type(
        source_path=out / f"{file_prefix}endpoint.yml",
        api=out / "surface.yaml",
        self_participant=self_participant,
        remote_participant=remote_participant,
        code_style=style,
        name_prefix=name_prefix,
        outbound_api=file_entry(out, styled_class("outbound_api", style), f"./{connector}.js", f"{stem('outbound_api')}.{suffix}"),
        inbound_api=file_entry(out, styled_class("inbound_api", style), f"./{connector}.js", f"{stem('inbound_api')}.{suffix}"),
        connector=file_entry(out, styled_class("connector", style), f"./{connector}.js", f"{connector}.{suffix}"),
        codec=user_file_entry(out, styled_class("codec", style), f"./{stem('codec')}.js", f"{stem('codec')}.{suffix}"),
        types=file_entry(out, styled_class("types", style), f"./{stem('types')}.js", f"{stem('types')}.{suffix}"),
        frpc_config=user_file_entry(out, styled_class("frpc_config", style), f"./{stem('config')}.js", f"{stem('config')}.{suffix}"),
    )


def typescript_endpoint(out: Path, *, style: CodeStyle = SCRIPT_STYLE, self_participant: str = "client", remote_participant: str = "server", file_prefix: str = "", dashed: bool = True, name_prefix: str = DEFAULT_NAME_PREFIX) -> TypescriptEndpointConfig:
    endpoint = _script_endpoint(TypescriptEndpointConfig, out, "ts", style=style, self_participant=self_participant, remote_participant=remote_participant, file_prefix=file_prefix, dashed=dashed, name_prefix=name_prefix)
    assert isinstance(endpoint, TypescriptEndpointConfig)
    return endpoint


def javascript_endpoint(out: Path, *, style: CodeStyle = SCRIPT_STYLE, self_participant: str = "client", remote_participant: str = "server", file_prefix: str = "", dashed: bool = True, name_prefix: str = DEFAULT_NAME_PREFIX) -> JavascriptEndpointConfig:
    endpoint = _script_endpoint(JavascriptEndpointConfig, out, "js", style=style, self_participant=self_participant, remote_participant=remote_participant, file_prefix=file_prefix, dashed=dashed, name_prefix=name_prefix)
    assert isinstance(endpoint, JavascriptEndpointConfig)
    return endpoint


def emit_checked(emitter: EmitterLike, endpoint: EndpointConfig, ir: Ir) -> None:
    assert_no_errors(emitter.emit(endpoint, ir))
