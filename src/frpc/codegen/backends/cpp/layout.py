from frpc.codegen.backends.cpp.ns import absolute_ns
from frpc.codegen.writer import Writer

GENERATED_BANNER = "// DO NOT EDIT - frpc generated file\n"


def with_banner(text: str) -> str:
    if text.startswith(GENERATED_BANNER):
        return text
    pragma = "#pragma once\n"
    if text.startswith(pragma):
        return f"{pragma}{GENERATED_BANNER}{text[len(pragma) :]}"
    return f"{GENERATED_BANNER}{text}"


def wrap_namespace(namespace: str, body: str) -> str:
    parts = [p for p in namespace.split("::") if p]
    if not parts:
        return body
    nested = "::".join(parts)
    w = Writer.c_family()
    w.line(f"namespace {nested} {{")
    w.line()
    w.include(body.rstrip("\n"))
    w.line()
    w.line(f"}}  // namespace {nested}")
    return w.text()


def qualify_type_ns(namespace: str) -> str:
    return absolute_ns(namespace)


def fn_def(signature: str, body: list[str], *, ctor_init: str | None = None) -> str:
    w = Writer.c_family()
    if ctor_init is not None:
        open_ = f"inline {signature} : {ctor_init} {{"
    else:
        open_ = f"inline {signature} {{"
    with w.block(open_, "}"):
        for line in body:
            w.line(line)
    return w.text().rstrip("\n")


def extend_with_members(section: list[str], members: list[str]) -> None:
    if not members:
        return
    if section and section[-1] != "":
        section.append("")
    section.extend(members)


def append_access_section(w: Writer, label: str, body: list[str]) -> None:
    content = list(body)
    while content and content[0] == "":
        content.pop(0)
    while content and content[-1] == "":
        content.pop()
    if not content:
        return
    w.line()
    w.line(label)
    w.line()
    with w.indent():
        for line in content:
            if "\n" in line:
                w.include(line)
            else:
                w.line(line)
