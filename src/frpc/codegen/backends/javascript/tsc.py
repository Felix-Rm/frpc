import shutil
import subprocess
import tempfile
from pathlib import Path

from frpc.issue import Issue


def compile_typescript_project(files: dict[str, str], out_dir: Path) -> list[Issue]:
    if shutil.which("tsc") is None:
        return [Issue.error("tsc not found on PATH; required when generating javascript")]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        staged: list[str] = []
        try:
            for name, text in files.items():
                path = work / name
                path.write_text(text, encoding="utf-8")
                staged.append(str(path))
        except OSError as e:
            return [Issue.error(f"failed to stage TypeScript project: {e}")]
        js_out = work / "out"
        js_out.mkdir()
        proc = subprocess.run(
            [
                "tsc",
                *staged,
                "--target",
                "ES2022",
                "--module",
                "ESNext",
                "--moduleResolution",
                "bundler",
                "--strict",
                "false",
                "--skipLibCheck",
                "--outDir",
                str(js_out),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        produced = list(js_out.rglob("*.js"))
        if proc.returncode != 0 or not produced:
            detail = (proc.stderr or proc.stdout or "unknown error").strip()
            return [Issue.error(f"tsc failed for javascript project: {detail}")]
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            for src in produced:
                (out_dir / src.name).write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
        except OSError as e:
            return [Issue.error(f"failed to write javascript project: {e}")]
    return []
