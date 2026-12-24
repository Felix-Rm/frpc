from pathlib import Path

import pytest

from frpc.codegen.writer import Writer


def test_python_and_c_family_indent():
    py = Writer.python()
    py.line("class A:")
    with py.indent():
        py.line("pass")
    assert py.text() == "class A:\n    pass\n"

    cpp = Writer.c_family()
    with cpp.block("if (ok) {", "}"):
        cpp.line("return;")
    assert cpp.text() == "if (ok) {\n  return;\n}\n"


def test_include_preserves_blank_lines_and_current_indent():
    w = Writer.c_family()
    w.line("namespace n {")
    with w.indent():
        w.include("int a;\n\nint b;")
    w.line("}")
    assert w.text() == "namespace n {\n  int a;\n\n  int b;\n}\n"


def test_pop_underflow_and_empty_text():
    w = Writer()
    assert w.text() == ""
    with pytest.raises(ValueError, match="indent underflow"):
        w.pop()


def test_write_to_creates_parent(tmp_path: Path):
    w = Writer.python()
    w.line("x = 1")
    path = tmp_path / "nested" / "mod.py"
    assert w.write_to(path) == []
    assert path.read_text(encoding="utf-8") == "x = 1\n"
