from pathlib import Path

import pytest

from frpc.config import ApiAlternative, ApiEnum, ApiLeaf, ApiNamespace, ApiStruct, ApiSurface
from frpc.frontend.api_surface import parse_api_surface
from frpc.issue import Issue

from tests.conftest import DEMO_LEAF_FQNS, RESOURCES, demo_surface

SURFACES = RESOURCES / "surfaces"

CASES = [
    ("surface.positive.yaml", []),
    (
        "surface.negative.yaml",
        [Issue.error("duplicate participant 'client'")],
    ),
]


@pytest.mark.parametrize(("name", "expected"), CASES, ids=[c[0] for c in CASES])
def test_parse_surface(name: str, expected: list[Issue]):
    _, issues = parse_api_surface(SURFACES / name)
    assert issues == expected


def test_positive_surface_matches_demo():
    surface, issues = parse_api_surface(SURFACES / "surface.positive.yaml")
    assert issues == []
    assert surface is not None
    demo = demo_surface()
    assert surface.version == demo.version
    assert surface.participants == demo.participants
    assert set(surface.data_types) == set(demo.data_types)
    struct_type = surface.data_types["struct_type"]
    assert isinstance(struct_type, ApiStruct)
    assert struct_type.fields == [("text", "string"), ("number", "i64")]
    enum_type = surface.data_types["enum_type"]
    assert isinstance(enum_type, ApiEnum)
    assert enum_type.variants == ["alpha", "beta", "gamma"]
    alternative = surface.data_types["alternative"]
    assert isinstance(alternative, ApiAlternative)
    assert alternative.variants == [("item", "struct_type"), ("text", "string")]
    fqns = set()
    for namespace in surface.api:
        assert isinstance(namespace, ApiNamespace)
        for entry in namespace.entries:
            assert isinstance(entry, ApiLeaf)
            fqns.add(f"{namespace.name}.{entry.name}")
    assert fqns == DEMO_LEAF_FQNS


def _write_surface(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "surface.yaml"
    path.write_text(text, encoding="utf-8")
    return path


MINIMAL = """\
version: "1.0.0"
participants:
  - client
  - server
api:
  - name: ping
    from: client
    to: server
    args: {}
    returns: void
"""


def test_minimal_surface_parses(tmp_path: Path):
    surface, issues = parse_api_surface(_write_surface(tmp_path, MINIMAL))
    assert issues == []
    assert isinstance(surface, ApiSurface)
    assert surface.data_types == {}
    leaf = surface.api[0]
    assert isinstance(leaf, ApiLeaf)
    assert leaf.name == "ping"
    assert leaf.returns == "void"
    assert leaf.oneway is False
    assert leaf.timeout_ms is None


def test_uppercase_names_warn_and_normalize(tmp_path: Path):
    text = """\
version: "1.0.0"
participants:
  - Client
  - Server
data_types:
  Token:
    kind: struct
    fields:
      Value: string
api:
  - name: Ping
    from: Client
    to: Server
    args: {}
    returns: void
"""
    surface, issues = parse_api_surface(_write_surface(tmp_path, text))
    assert surface is not None
    assert surface.participants == {"client", "server"}
    assert "token" in surface.data_types
    token = surface.data_types["token"]
    assert isinstance(token, ApiStruct)
    assert token.fields == [("value", "string")]
    leaf = surface.api[0]
    assert isinstance(leaf, ApiLeaf)
    assert leaf.name == "ping"
    assert all(issue.severity == Issue.Severity.WARNING for issue in issues)
    assert any("Client" in issue.message for issue in issues)


PARSE_ERRORS = [
    ("not-a-mapping", "- item\n", "config root must be a mapping"),
    ("bad-version", MINIMAL.replace('"1.0.0"', '"1.0"'), 'version must be a string matching MAJOR.MINOR.PATCH (e.g. "1.0.0")'),
    ("unknown-top", MINIMAL + "extra: true\n", "unknown top-level keys: ['extra']"),
    ("empty-participants", 'version: "1.0.0"\nparticipants: []\napi: []\n', "participants must be a non-empty list"),
    ("missing-api", 'version: "1.0.0"\nparticipants: [client, server]\n', "api is required"),
    ("bad-kind", MINIMAL + "data_types:\n  token:\n    kind: union\n", "data_types.token: kind must be struct|enum|alternative"),
    ("empty-enum", 'version: "1.0.0"\nparticipants: [client]\ndata_types:\n  status:\n    kind: enum\n    variants: []\napi: []\n', "data_types.status: enum variants must be a non-empty list"),
    ("empty-alternative", 'version: "1.0.0"\nparticipants: [client]\ndata_types:\n  result:\n    kind: alternative\n    variants: {}\napi: []\n', "data_types.result: alternative needs at least one variant"),
    ("same-from-to", MINIMAL.replace("to: server", "to: client"), "rpc ping: from and to must differ"),
    ("unknown-from", MINIMAL.replace("from: client", "from: other"), "rpc ping: from 'other' is not a participant"),
    ("returns-and-oneway", MINIMAL.replace("returns: void", "returns: void\n    oneway: true"), "rpc ping: exactly one of returns or oneway: true is required"),
    ("oneway-false", MINIMAL.replace("returns: void", "oneway: false"), "rpc ping: oneway must be boolean true"),
    ("timeout-on-oneway", MINIMAL.replace("returns: void", "oneway: true\n    timeout: 10"), "rpc ping: timeout is not allowed on oneway"),
    ("bad-timeout", MINIMAL + "    timeout: -1\n", "rpc ping: timeout must be a non-negative integer (ms)"),
    ("duplicate-rpc-args", MINIMAL.replace("args: {}", "args: {Value: i32, value: u32}"), "rpc ping: duplicate arg 'value'"),
]


@pytest.mark.parametrize(("name", "text", "message"), PARSE_ERRORS, ids=[c[0] for c in PARSE_ERRORS])
def test_surface_parse_errors(tmp_path: Path, name: str, text: str, message: str):
    del name
    surface, issues = parse_api_surface(_write_surface(tmp_path, text))
    assert surface is None
    assert issues[-1] == Issue.error(message)


def test_surface_accumulates_independent_errors(tmp_path: Path):
    text = """\
version: "1.0"
participants:
  - client
  - client
api:
  - name: ping
    from: client
    to: client
    args: {}
    returns: void
"""
    surface, issues = parse_api_surface(_write_surface(tmp_path, text))
    assert surface is None
    assert issues == [
        Issue.error('version must be a string matching MAJOR.MINOR.PATCH (e.g. "1.0.0")'),
        Issue.error("duplicate participant 'client'"),
        Issue.error("rpc ping: from and to must differ"),
    ]


def test_missing_surface_file(tmp_path: Path):
    surface, issues = parse_api_surface(tmp_path / "missing.yaml")
    assert surface is None
    assert issues[0].severity == Issue.Severity.ERROR
    assert issues[0].message.startswith("cannot read ")


def test_invalid_surface_yaml(tmp_path: Path):
    surface, issues = parse_api_surface(_write_surface(tmp_path, "version: [\n"))
    assert surface is None
    assert issues[0].message.startswith("invalid YAML in ")


def test_nested_namespace_parses(tmp_path: Path):
    text = """\
version: "1.0.0"
participants: [client, server]
api:
  - namespace: auth
    api:
      - namespace: session
        api:
          - name: login
            from: client
            to: server
            args: { user: string }
            returns: void
"""
    surface, issues = parse_api_surface(_write_surface(tmp_path, text))
    assert issues == []
    assert surface is not None
    outer = surface.api[0]
    assert isinstance(outer, ApiNamespace)
    inner = outer.entries[0]
    assert isinstance(inner, ApiNamespace)
    leaf = inner.entries[0]
    assert isinstance(leaf, ApiLeaf)
    assert (outer.name, inner.name, leaf.name) == ("auth", "session", "login")
