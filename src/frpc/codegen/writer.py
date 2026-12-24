from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from frpc.codegen.common import write_text
from frpc.issue import Issue


class Writer:
    def __init__(self, *, indent: str = "    ") -> None:
        self._indent = indent
        self._level = 0
        self._lines: list[str] = []

    @classmethod
    def python(cls) -> Writer:
        return cls(indent="    ")

    @classmethod
    def c_family(cls) -> Writer:
        return cls(indent="  ")

    def line(self, text: str = "") -> None:
        if text:
            self._lines.append(f"{self._indent * self._level}{text}")
        else:
            self._lines.append("")

    def include(self, text: str) -> None:
        prefix = self._indent * self._level
        for raw in text.splitlines():
            self._lines.append(f"{prefix}{raw}" if raw else "")

    def push(self) -> None:
        self._level += 1

    def pop(self) -> None:
        if self._level == 0:
            raise ValueError("indent underflow")
        self._level -= 1

    @contextmanager
    def indent(self) -> Iterator[None]:
        self.push()
        try:
            yield
        finally:
            self.pop()

    @contextmanager
    def block(self, open: str, close: str) -> Iterator[None]:
        self.line(open)
        with self.indent():
            yield
        self.line(close)

    def text(self) -> str:
        if not self._lines:
            return ""
        return "\n".join(self._lines) + "\n"

    def write_to(self, path: Path) -> list[Issue]:
        return write_text(path, self.text())
