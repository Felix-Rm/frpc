from frpc.codegen.codestyle import format_ident
from frpc.config import CodeStyle


def absolute_ns(namespace: str) -> str:
    parts = [p for p in namespace.split("::") if p]
    if not parts:
        return ""
    return "::" + "::".join(parts)


def qualify_name(namespace: str, name: str) -> str:
    ns = absolute_ns(namespace)
    return f"{ns}::{name}" if ns else name


def cfg_sym(kind: str, name: str, config_ns: str, style: CodeStyle) -> str:
    styled = "::".join(format_ident(part, getattr(style, kind)) for part in name.split("::"))
    return qualify_name(config_ns, styled)
