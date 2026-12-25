import re

from frpc.codegen.codestyle import format_ident
from frpc.config import CodeStyle

PLACEHOLDER_RE = re.compile(
    r"\$\{"
    r"(namespace|classname|correlation_parity|"
    r"(?:(cfg|pfx)::)?(cls|typ|fn|mem|enm)::([a-z][a-z0-9_]*(?:::[a-z][a-z0-9_]*)*)"
    r")\}"
)

_KIND_ATTR = {
    "cls": "classes",
    "typ": "types",
    "fn": "functions",
    "mem": "members",
    "enm": "enums",
}


def _style_ident(kind: str, name: str, style: CodeStyle) -> str:
    return format_ident(name, getattr(style, kind))


def _qualify(namespace: str, name: str) -> str:
    parts = [p for p in namespace.split("::") if p]
    if not parts:
        return name
    return f"::{'::'.join(parts)}::{name}"


def apply_placeholders(
    text: str,
    style: CodeStyle,
    *,
    namespace: str,
    classname: str | None = None,
    config_ns: str | None = None,
    prefix: str | None = None,
    correlation_parity: int | None = None,
) -> str:
    def repl(match: re.Match[str]) -> str:
        whole = match.group(1)
        if whole == "namespace":
            return namespace
        if whole == "classname":
            if classname is None:
                raise ValueError("${classname} is only valid in connector resources")
            return classname
        if whole == "correlation_parity":
            if correlation_parity is None:
                raise ValueError("${correlation_parity} is only valid in connector resources")
            return str(correlation_parity)
        scope, kind, name = match.group(2), match.group(3), match.group(4)
        assert kind is not None and name is not None
        attr = _KIND_ATTR[kind]
        styled = "::".join(_style_ident(attr, part, style) for part in name.split("::"))
        if scope == "cfg":
            if config_ns is None:
                raise ValueError(f"${{cfg::{kind}::{name}}} needs a config namespace")
            return _qualify(config_ns, styled)
        if scope == "pfx":
            if prefix is None:
                raise ValueError(f"${{pfx::{kind}::{name}}} needs a name prefix")
            if kind != "fn":
                raise ValueError(f"${{pfx::{kind}::{name}}}: pfx only supports fn")
            return _style_ident("functions", f"{prefix}_{name}", style)
        return styled

    return PLACEHOLDER_RE.sub(repl, text)


def style_default_config(text: str, *, namespace: str, style: CodeStyle) -> str:
    return apply_placeholders(text, style, namespace=namespace)


def style_default_connector(
    text: str,
    *,
    namespace: str,
    classname: str,
    config_ns: str,
    style: CodeStyle,
    prefix: str | None = None,
    correlation_parity: int = 0,
) -> str:
    return apply_placeholders(
        text,
        style,
        namespace=namespace,
        classname=classname,
        config_ns=config_ns,
        prefix=prefix,
        correlation_parity=correlation_parity,
    )
