import shutil
from pathlib import Path

import pytest

from frpc.run import main

from tests.conftest import RESOURCES

GENERATED = {
    "python": ("outbound_api.py", "class OutboundApi", "set_u16"),
    "cpp": ("outbound_api.hpp", "class outbound_api", "set_u16"),
    "typescript": ("outbound-api.ts", "export class OutboundApi", "setU16"),
    "javascript": ("outbound-api.js", "export class OutboundApi", "setU16"),
}


def _stage_endpoint(tmp_path: Path, language: str) -> Path:
    surfaces = tmp_path / "surfaces"
    surfaces.mkdir()
    shutil.copy(RESOURCES / "surfaces" / "surface.positive.yaml", surfaces / "surface.positive.yaml")
    endpoints = tmp_path / "endpoints"
    endpoints.mkdir()
    endpoint = endpoints / f"endpoint.{language}.positive.yaml"
    shutil.copy(RESOURCES / "endpoints" / endpoint.name, endpoint)
    return endpoint


@pytest.mark.parametrize("language", ["python", "cpp", "typescript", "javascript"])
def test_run_positive_endpoint(tmp_path: Path, language: str):
    endpoint = _stage_endpoint(tmp_path, language)
    assert main([str(endpoint)]) == 0
    filename, classname, method = GENERATED[language]
    outbound = (tmp_path / "endpoints" / "generated" / filename).read_text(encoding="utf-8")
    assert classname in outbound
    assert "empty" in outbound
    assert method in outbound


def test_run_bad_endpoint_returns_error(tmp_path: Path):
    bad = tmp_path / "bad.yml"
    bad.write_text("generation: {}\n", encoding="utf-8")
    assert main([str(bad)]) == 1


def test_run_missing_surface_returns_error(tmp_path: Path):
    endpoint = _stage_endpoint(tmp_path, "python")
    (tmp_path / "surfaces" / "surface.positive.yaml").unlink()
    assert main([str(endpoint)]) == 1


def test_run_surface_error_returns_error(tmp_path: Path):
    endpoint = _stage_endpoint(tmp_path, "python")
    (tmp_path / "surfaces" / "surface.positive.yaml").write_text(
        (RESOURCES / "surfaces" / "surface.negative.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    assert main([str(endpoint)]) == 1


def test_run_unknown_participant_returns_error(tmp_path: Path):
    endpoint = _stage_endpoint(tmp_path, "python")
    endpoint.write_text(endpoint.read_text(encoding="utf-8").replace("self: client", "self: ghost"), encoding="utf-8")
    assert main([str(endpoint)]) == 1
