import os
import shutil
import subprocess
from pathlib import Path

import pytest

from frpc.codegen.backends.cpp.emit import Emitter

from tests.conftest import copy_runtime, cpp_endpoint, emit_checked, peer_ir


def _cxx_compiler() -> str | None:
    for name in (os.environ.get("CXX"), "c++", "g++", "clang++"):
        if name and shutil.which(name):
            return name
    return None


def _emit_peer(out: Path, prefix: str, self_participant: str, remote_participant: str) -> None:
    emit_checked(Emitter(), cpp_endpoint(out, self_participant=self_participant, remote_participant=remote_participant, file_prefix=f"{prefix}_", namespace_root=prefix), peer_ir(self_participant, remote_participant))


@pytest.mark.skipif(shutil.which("cmake") is None or _cxx_compiler() is None, reason="cmake and a C++ compiler are required")
def test_generated_cpp_loopback(tmp_path: Path):
    copy_runtime("cpp", tmp_path)
    _emit_peer(tmp_path, "client", "client", "server")
    _emit_peer(tmp_path, "server", "server", "client")

    build = tmp_path / "build"
    env = os.environ.copy()
    env["CCACHE_BASEDIR"] = str(tmp_path)
    configure = subprocess.run(["cmake", "-S", str(tmp_path), "-B", str(build), f"-DCMAKE_CXX_COMPILER={_cxx_compiler()}"], check=False, capture_output=True, text=True, env=env)
    assert configure.returncode == 0, configure.stdout + configure.stderr

    compile_run = subprocess.run(["cmake", "--build", str(build), "--parallel"], check=False, capture_output=True, text=True, env=env)
    assert compile_run.returncode == 0, compile_run.stdout + compile_run.stderr

    binary = build / "frpc_loopback"
    if not binary.exists():
        binary = build / "Debug" / "frpc_loopback.exe"
    run = subprocess.run([str(binary)], check=False, capture_output=True, text=True)
    assert run.returncode == 0, run.stdout + run.stderr
