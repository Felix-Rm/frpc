import shutil
import subprocess
from pathlib import Path

import pytest

from frpc.codegen.backends.typescript.emit import Emitter

from tests.conftest import copy_runtime, emit_checked, peer_ir, typescript_endpoint


def _emit_peer(out: Path, prefix: str, self_participant: str, remote_participant: str) -> None:
    emit_checked(Emitter(), typescript_endpoint(out, self_participant=self_participant, remote_participant=remote_participant, file_prefix=f"{prefix}_", dashed=False), peer_ir(self_participant, remote_participant))


@pytest.mark.skipif(shutil.which("node") is None or shutil.which("tsc") is None, reason="node and tsc are required")
def test_generated_ts_loopback(tmp_path: Path):
    copy_runtime("ts", tmp_path)
    _emit_peer(tmp_path, "client", "client", "server")
    _emit_peer(tmp_path, "server", "server", "client")

    sources = sorted(str(path) for path in tmp_path.glob("*.ts"))
    compile_run = subprocess.run(["tsc", *sources, "--target", "ES2022", "--module", "ESNext", "--moduleResolution", "bundler", "--strict", "false", "--skipLibCheck", "--outDir", str(tmp_path)], check=False, capture_output=True, text=True, cwd=tmp_path)
    assert compile_run.returncode == 0, compile_run.stdout + compile_run.stderr

    run = subprocess.run(["node", str(tmp_path / "loopback.js")], check=False, capture_output=True, text=True, cwd=tmp_path)
    assert run.returncode == 0, run.stdout + run.stderr
