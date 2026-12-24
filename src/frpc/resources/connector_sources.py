from pathlib import Path

from frpc.codegen.placeholders import style_default_connector
from frpc.codegen.backends.javascript.tsc import compile_typescript_file
from frpc.issue import Issue
from frpc.config import CodeStyle, Language

THIS_DIR = Path(__file__).parent

CONNECTOR_FILES: dict[Language, Path] = {
    Language.CPP: THIS_DIR / "cpp" / "frpc_connector.hpp",
    Language.PYTHON: THIS_DIR / "python" / "frpc_connector.py",
    Language.TYPESCRIPT: THIS_DIR / "typescript" / "frpc-connector.ts",
    Language.JAVASCRIPT: THIS_DIR / "typescript" / "frpc-connector.ts",
}

CONNECTOR_IMPL_FILES: dict[Language, Path] = {
    Language.CPP: THIS_DIR / "cpp" / "frpc_connector.cpp",
}

CONNECTOR_IPP_FILES: dict[Language, Path] = {
    Language.CPP: THIS_DIR / "cpp" / "frpc_connector.ipp",
}

CONNECTOR_SUFFIXES: dict[Language, str] = {
    Language.CPP: ".hpp",
    Language.PYTHON: ".py",
    Language.TYPESCRIPT: ".ts",
    Language.JAVASCRIPT: ".js",
}


def _rewrite_connector(text: str, lang: Language, config_import: str | None) -> str:
    if not config_import:
        return text
    if lang is Language.PYTHON:
        return text.replace("from frpc_config import", f"from {config_import} import")
    if lang in (Language.TYPESCRIPT, Language.JAVASCRIPT):
        return text.replace('"./frpc-config.js"', f'"{config_import}"')
    return text


def copy_connector_resource(
    lang: Language,
    target: Path,
    *,
    config_import: str | None = None,
    config_source: Path | None = None,
    name_prefix: str | None = None,
    classname: str,
    style: CodeStyle,
) -> list[Issue]:
    source = CONNECTOR_FILES[lang]
    path = target if target.suffix else target.with_suffix(CONNECTOR_SUFFIXES[lang])
    try:
        text = style_default_connector(
            _rewrite_connector(source.read_text(encoding="utf-8"), lang, config_import),
            namespace="",
            classname=classname,
            config_ns="",
            style=style,
            prefix=name_prefix,
        )
    except OSError as e:
        return [Issue.error(f"failed to read connector resource: {e}")]
    warning = "# DO NOT EDIT - frpc generated file\n\n" if lang is Language.PYTHON else "// DO NOT EDIT - frpc generated file\n\n"
    text = warning + text
    if lang is Language.JAVASCRIPT:
        extras: dict[str, Path] = {}
        if config_import and config_source is not None:
            extras[Path(config_import).name.replace(".js", ".ts")] = config_source
        return compile_typescript_file(source, path, source_text=text, extra_modules=extras)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError as e:
        return [Issue.error(f"failed to write connector to {path}: {e}")]
    return []
