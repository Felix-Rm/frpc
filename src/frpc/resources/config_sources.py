from pathlib import Path

from frpc.codegen.placeholders import style_default_config
from frpc.codegen.backends.javascript.tsc import compile_typescript_file
from frpc.issue import Issue
from frpc.config import CodeStyle, Language

THIS_DIR = Path(__file__).parent

CONFIG_FILES: dict[Language, Path] = {
    Language.CPP: THIS_DIR / "cpp" / "frpc_config.hpp",
    Language.PYTHON: THIS_DIR / "python" / "frpc_config.py",
    Language.TYPESCRIPT: THIS_DIR / "typescript" / "frpc-config.ts",
    Language.JAVASCRIPT: THIS_DIR / "typescript" / "frpc-config.ts",
}

CONFIG_IMPL_FILES: dict[Language, Path] = {
    Language.CPP: THIS_DIR / "cpp" / "frpc_config.ipp",
}

CONFIG_SUFFIXES: dict[Language, str] = {
    Language.CPP: ".hpp",
    Language.PYTHON: ".py",
    Language.TYPESCRIPT: ".ts",
    Language.JAVASCRIPT: ".js",
}


def copy_config_resource(lang: Language, target: Path, *, style: CodeStyle) -> list[Issue]:
    source = CONFIG_FILES[lang]
    path = target if target.suffix else target.with_suffix(CONFIG_SUFFIXES[lang])
    warning = "# DO NOT EDIT - frpc generated file\n\n" if lang is Language.PYTHON else "// DO NOT EDIT - frpc generated file\n\n"
    styled = style_default_config(source.read_text(encoding="utf-8"), namespace="", style=style)
    if lang is Language.JAVASCRIPT:
        return compile_typescript_file(source, path, source_text=warning + styled)
    try:
        text = warning + styled
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError as e:
        return [Issue.error(f"failed to write frpc_config to {path}: {e}")]
    return []
