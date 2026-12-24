from pathlib import Path

import pytest

from frpc.config import (
    DEFAULT_NAME_PREFIX,
    CppEndpointConfig,
    IdentStyle,
    JavascriptEndpointConfig,
    PythonEndpointConfig,
    TypescriptEndpointConfig,
)
from frpc.frontend.endpoint_config import parse_endpoint_config
from frpc.issue import Issue

from tests.conftest import RESOURCES

ENDPOINTS = RESOURCES / "endpoints"

CASES = [
    ("endpoint.python.positive.yaml", []),
    (
        "endpoint.python.negative.yaml",
        [Issue.error("files.outbound-api: unknown keys ['namespace']")],
    ),
    ("endpoint.cpp.positive.yaml", []),
    (
        "endpoint.cpp.negative.yaml",
        [Issue.error("files.outbound-api: missing required keys ['namespace']")],
    ),
    ("endpoint.typescript.positive.yaml", []),
    (
        "endpoint.typescript.negative.yaml",
        [Issue.error("generation.files missing roles: ['inbound-api', 'connector', 'codec', 'types', 'frpc_config']")],
    ),
    ("endpoint.javascript.positive.yaml", []),
    (
        "endpoint.javascript.negative.yaml",
        [
            Issue.error("participants.self and participants.remote must differ"),
            Issue.error("generation.files missing roles: ['types']"),
        ],
    ),
]


@pytest.mark.parametrize(("name", "expected"), CASES, ids=[c[0] for c in CASES])
def test_parse_endpoint(name: str, expected: list[Issue]):
    _, issues = parse_endpoint_config(ENDPOINTS / name)
    assert issues == expected


def test_python_endpoint_resolves_relative_paths():
    cfg, issues = parse_endpoint_config(ENDPOINTS / "endpoint.python.positive.yaml")
    assert issues == []
    assert isinstance(cfg, PythonEndpointConfig)
    assert cfg.self_participant == "client"
    assert cfg.remote_participant == "server"
    assert cfg.name_prefix == DEFAULT_NAME_PREFIX
    assert cfg.code_style.classes is IdentStyle.PASCAL
    assert cfg.code_style.functions is IdentStyle.SNAKE
    assert cfg.api == (RESOURCES / "surfaces" / "surface.positive.yaml").resolve()
    assert cfg.outbound_api.path == (ENDPOINTS / "generated" / "outbound_api.py").resolve()
    assert cfg.codec.user_defined is False
    assert cfg.frpc_config.user_defined is False


def test_cpp_endpoint_file_roles():
    cfg, issues = parse_endpoint_config(ENDPOINTS / "endpoint.cpp.positive.yaml")
    assert issues == []
    assert isinstance(cfg, CppEndpointConfig)
    assert cfg.name_prefix == DEFAULT_NAME_PREFIX
    assert cfg.outbound_api.source_path is not None
    assert cfg.outbound_api.impl_header_path is not None
    assert cfg.outbound_api.impl_import_path == "generated/outbound_api.ipp"
    assert cfg.types.source_path is None
    assert cfg.types.impl_header_path is None
    assert cfg.codec.user_defined is False
    assert cfg.connector.namespace == "frpc::connector"


def test_script_endpoint_types():
    ts, ts_issues = parse_endpoint_config(ENDPOINTS / "endpoint.typescript.positive.yaml")
    js, js_issues = parse_endpoint_config(ENDPOINTS / "endpoint.javascript.positive.yaml")
    assert ts_issues == []
    assert js_issues == []
    assert isinstance(ts, TypescriptEndpointConfig)
    assert isinstance(js, JavascriptEndpointConfig)
    assert ts.outbound_api.path.name == "outbound-api.ts"
    assert js.outbound_api.path.name == "outbound-api.js"


def _copy_endpoint(tmp_path: Path, name: str = "endpoint.python.positive.yaml") -> Path:
    surfaces = tmp_path / "surfaces"
    surfaces.mkdir()
    (surfaces / "surface.positive.yaml").write_text((RESOURCES / "surfaces" / "surface.positive.yaml").read_text(encoding="utf-8"), encoding="utf-8")
    endpoints = tmp_path / "endpoints"
    endpoints.mkdir()
    path = endpoints / name
    path.write_text((ENDPOINTS / name).read_text(encoding="utf-8"), encoding="utf-8")
    return path


def test_endpoint_prefix_and_user_defined(tmp_path: Path):
    path = _copy_endpoint(tmp_path)
    text = path.read_text(encoding="utf-8")
    text = text.replace("  language: python\n", "  language: python\n  prefix: rpc\n")
    text = text.replace("      user-defined: false\n", "      user-defined: true\n", 1)
    path.write_text(text, encoding="utf-8")
    cfg, issues = parse_endpoint_config(path)
    assert issues == []
    assert isinstance(cfg, PythonEndpointConfig)
    assert cfg.name_prefix == "rpc"
    assert cfg.codec.user_defined is True
    assert cfg.frpc_config.user_defined is False


def test_endpoint_rejects_unknown_language(tmp_path: Path):
    path = _copy_endpoint(tmp_path)
    path.write_text(path.read_text(encoding="utf-8").replace("language: python", "language: rust"), encoding="utf-8")
    cfg, issues = parse_endpoint_config(path)
    assert cfg is None
    assert issues == [Issue.error("generation.language must be one of: cpp, python, typescript, javascript")]


def test_endpoint_rejects_bad_codestyle(tmp_path: Path):
    path = _copy_endpoint(tmp_path)
    path.write_text(path.read_text(encoding="utf-8").replace("classes: PascalCase", "classes: kebab"), encoding="utf-8")
    cfg, issues = parse_endpoint_config(path)
    assert cfg is None
    assert issues == [Issue.error("generation.codestyle.classes must be one of: snake_case, camelCase, PascalCase, m_snake_case")]


def test_endpoint_rejects_empty_prefix(tmp_path: Path):
    path = _copy_endpoint(tmp_path)
    path.write_text(path.read_text(encoding="utf-8").replace("  language: python\n", '  language: python\n  prefix: ""\n'), encoding="utf-8")
    cfg, issues = parse_endpoint_config(path)
    assert cfg is None
    assert issues == [Issue.error("generation.prefix must be a non-empty string")]


def test_endpoint_rejects_non_boolean_user_defined(tmp_path: Path):
    path = _copy_endpoint(tmp_path)
    path.write_text(path.read_text(encoding="utf-8").replace("user-defined: false", "user-defined: maybe", 1), encoding="utf-8")
    cfg, issues = parse_endpoint_config(path)
    assert cfg is None
    assert issues == [Issue.error("files.codec.user-defined must be a boolean")]


def test_endpoint_rejects_missing_api(tmp_path: Path):
    path = _copy_endpoint(tmp_path)
    lines = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("api:")]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    cfg, issues = parse_endpoint_config(path)
    assert cfg is None
    assert issues == [Issue.error("missing required key 'api'")]


def test_endpoint_rejects_unknown_file_role(tmp_path: Path):
    path = _copy_endpoint(tmp_path)
    path.write_text(path.read_text(encoding="utf-8") + "    extra:\n      classname: Extra\n      import: extra\n      path: extra.py\n", encoding="utf-8")
    cfg, issues = parse_endpoint_config(path)
    assert cfg is None
    assert issues == [Issue.error("generation.files unknown roles: ['extra']")]


def test_endpoint_accumulates_independent_errors(tmp_path: Path):
    path = _copy_endpoint(tmp_path)
    text = path.read_text(encoding="utf-8")
    text = text.replace("remote: server", "remote: client")
    text = text.replace("language: python", "language: rust")
    path.write_text(text, encoding="utf-8")
    cfg, issues = parse_endpoint_config(path)
    assert cfg is None
    assert issues == [
        Issue.error("participants.self and participants.remote must differ"),
        Issue.error("generation.language must be one of: cpp, python, typescript, javascript"),
    ]


def test_missing_endpoint_file(tmp_path: Path):
    cfg, issues = parse_endpoint_config(tmp_path / "missing.yml")
    assert cfg is None
    assert issues[0].message.startswith("cannot read ")


def test_invalid_endpoint_yaml(tmp_path: Path):
    path = tmp_path / "bad.yml"
    path.write_text("generation: [\n", encoding="utf-8")
    cfg, issues = parse_endpoint_config(path)
    assert cfg is None
    assert issues[0].message.startswith("invalid YAML in ")
