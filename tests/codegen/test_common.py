from pathlib import Path

from frpc.codegen.common import has_errors, write_text
from frpc.issue import Issue


def test_write_text_creates_parents(tmp_path: Path):
    path = tmp_path / "a" / "b.txt"
    assert write_text(path, "hello\n") == []
    assert path.read_text(encoding="utf-8") == "hello\n"


def test_write_text_reports_os_error(tmp_path: Path):
    path = tmp_path / "dir"
    path.mkdir()
    issues = write_text(path, "nope")
    assert len(issues) == 1
    assert issues[0].severity == Issue.Severity.ERROR
    assert "failed to write" in issues[0].message


def test_has_errors_ignores_warnings():
    assert not has_errors([Issue.warning("w")])
    assert has_errors([Issue.warning("w"), Issue.error("e")])
