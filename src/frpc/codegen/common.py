from pathlib import Path

from frpc.issue import Issue


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def write_text(path: Path, content: str) -> list[Issue]:
    try:
        ensure_parent(path)
        path.write_text(content, encoding="utf-8")
    except OSError as e:
        return [Issue.error(f"failed to write {path}: {e}")]
    return []


def has_errors(issues: list[Issue]) -> bool:
    return any(issue.severity == Issue.Severity.ERROR for issue in issues)
