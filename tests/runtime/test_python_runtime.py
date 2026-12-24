import subprocess
import sys
from pathlib import Path

from frpc.codegen.backends.python.emit import Emitter

from tests.conftest import copy_runtime, emit_checked, peer_ir, python_endpoint


def _emit_peer(out: Path, prefix: str, self_participant: str, remote_participant: str) -> None:
    emit_checked(Emitter(), python_endpoint(out, self_participant=self_participant, remote_participant=remote_participant, file_prefix=f"{prefix}_", module_prefix=""), peer_ir(self_participant, remote_participant))


def test_generated_python_loopback(tmp_path: Path):
    package = tmp_path / "pyrt"
    package.mkdir()
    copy_runtime("py", package)
    _emit_peer(package, "client", "client", "server")
    _emit_peer(package, "server", "server", "client")
    run = subprocess.run([sys.executable, "-m", "pyrt.loopback"], check=False, capture_output=True, text=True, cwd=tmp_path)
    assert run.returncode == 0, run.stdout + run.stderr
