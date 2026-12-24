import shutil
import subprocess
from pathlib import Path

import pytest

from frpc.codegen.backends.javascript.emit import Emitter

from tests.conftest import copy_runtime, emit_checked, javascript_endpoint, peer_ir


def _emit_peer(out: Path, prefix: str, self_participant: str, remote_participant: str) -> None:
    emit_checked(Emitter(), javascript_endpoint(out, self_participant=self_participant, remote_participant=remote_participant, file_prefix=f"{prefix}_", dashed=False), peer_ir(self_participant, remote_participant))


@pytest.mark.skipif(shutil.which("node") is None or shutil.which("tsc") is None, reason="node and tsc are required")
def test_generated_js_loopback(tmp_path: Path):
    copy_runtime("js", tmp_path)
    _emit_peer(tmp_path, "client", "client", "server")
    _emit_peer(tmp_path, "server", "server", "client")
    run = subprocess.run(["node", str(tmp_path / "loopback.mjs")], check=False, capture_output=True, text=True, cwd=tmp_path)
    assert run.returncode == 0, run.stdout + run.stderr
