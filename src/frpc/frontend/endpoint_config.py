from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from frpc.config import (
    DEFAULT_NAME_PREFIX,
    CodeStyle,
    CppEndpointConfig,
    EndpointConfig,
    FileEntry,
    IdentStyle,
    JavascriptEndpointConfig,
    Language,
    PythonEndpointConfig,
    TypescriptEndpointConfig,
    UserFileEntry,
)
from frpc.frontend.common import ParseFail, require_keys, require_mapping, require_str
from frpc.issue import Issue

CODESTYLE_KEYS = ("classes", "functions", "types", "members", "enums")

FILE_ROLES = (
    "outbound-api",
    "inbound-api",
    "connector",
    "codec",
    "types",
    "frpc_config",
)

CPP_ROLES_WITH_SOURCE = frozenset({"outbound-api", "inbound-api", "connector"})
CPP_ROLES_WITH_IMPL = frozenset({"outbound-api", "inbound-api", "connector", "codec", "frpc_config"})

USER_DEFINED_ROLES = frozenset({"codec", "frpc_config"})

KEYS_BY_LANGUAGE: dict[Language, frozenset[str]] = {
    Language.CPP: frozenset({"classname", "namespace", "import", "header"}),
    Language.PYTHON: frozenset({"classname", "import", "path"}),
    Language.TYPESCRIPT: frozenset({"classname", "import", "path"}),
    Language.JAVASCRIPT: frozenset({"classname", "import", "path"}),
}

MODULE_CONFIGS: dict[Language, type[PythonEndpointConfig] | type[TypescriptEndpointConfig] | type[JavascriptEndpointConfig]] = {
    Language.PYTHON: PythonEndpointConfig,
    Language.TYPESCRIPT: TypescriptEndpointConfig,
    Language.JAVASCRIPT: JavascriptEndpointConfig,
}


@dataclass(frozen=True, slots=True)
class ModuleFileFields:
    classname: str
    import_path: str
    path: Path
    user_defined: bool | None = None


@dataclass(frozen=True, slots=True)
class CppFileFields:
    classname: str
    import_path: str
    header_path: Path
    source_path: Path | None
    namespace: str
    impl_header_path: Path | None
    impl_import_path: str | None
    user_defined: bool | None = None


def _resolve_path(base_dir: Path, raw: str) -> Path:
    path = Path(raw)
    if not path.is_absolute():
        path = (base_dir / path).resolve()
    else:
        path = path.resolve()
    return path


def _expected_keys(role: str, language: Language) -> set[str]:
    expected = set(KEYS_BY_LANGUAGE[language])
    if language is Language.CPP and role in CPP_ROLES_WITH_SOURCE:
        expected.add("source")
    if language is Language.CPP and role in CPP_ROLES_WITH_IMPL:
        expected.add("impl")
        expected.add("impl-import")
    if role in USER_DEFINED_ROLES:
        expected.add("user-defined")
    return expected


def _user_defined(role: str, entry: dict[str, Any]) -> bool | None:
    if role not in USER_DEFINED_ROLES:
        return None
    flag = entry["user-defined"]
    if not isinstance(flag, bool):
        raise ParseFail(f"files.{role}.user-defined must be a boolean")
    return flag


def _checked_module_fields(role: str, raw: object, language: Language, base_dir: Path) -> ModuleFileFields:
    entry = require_mapping(raw, f"files.{role}")
    require_keys(entry, _expected_keys(role, language), f"files.{role}")
    return ModuleFileFields(
        classname=require_str(entry["classname"], f"files.{role}.classname"),
        import_path=require_str(entry["import"], f"files.{role}.import"),
        path=_resolve_path(base_dir, require_str(entry["path"], f"files.{role}.path")),
        user_defined=_user_defined(role, entry),
    )


def _checked_cpp_fields(role: str, raw: object, base_dir: Path) -> CppFileFields:
    entry = require_mapping(raw, f"files.{role}")
    require_keys(entry, _expected_keys(role, Language.CPP), f"files.{role}")
    source_path = None
    if role in CPP_ROLES_WITH_SOURCE:
        source_path = _resolve_path(base_dir, require_str(entry["source"], f"files.{role}.source"))
    impl_header_path = None
    impl_import_path = None
    if role in CPP_ROLES_WITH_IMPL:
        impl_header_path = _resolve_path(base_dir, require_str(entry["impl"], f"files.{role}.impl"))
        impl_import_path = require_str(entry["impl-import"], f"files.{role}.impl-import")
    return CppFileFields(
        classname=require_str(entry["classname"], f"files.{role}.classname"),
        import_path=require_str(entry["import"], f"files.{role}.import"),
        header_path=_resolve_path(base_dir, require_str(entry["header"], f"files.{role}.header")),
        source_path=source_path,
        namespace=require_str(entry["namespace"], f"files.{role}.namespace"),
        impl_header_path=impl_header_path,
        impl_import_path=impl_import_path,
        user_defined=_user_defined(role, entry),
    )


def _cpp_file(role: str, raw: object, base_dir: Path) -> CppEndpointConfig.FileEntry:
    fields = _checked_cpp_fields(role, raw, base_dir)
    return CppEndpointConfig.FileEntry(
        classname=fields.classname,
        import_path=fields.import_path,
        header_path=fields.header_path,
        source_path=fields.source_path,
        namespace=fields.namespace,
        impl_header_path=fields.impl_header_path,
        impl_import_path=fields.impl_import_path,
    )


def _cpp_user_file(role: str, raw: object, base_dir: Path) -> CppEndpointConfig.UserFileEntry:
    fields = _checked_cpp_fields(role, raw, base_dir)
    if fields.user_defined is None:
        raise ParseFail(f"files.{role}.user-defined must be a boolean")
    return CppEndpointConfig.UserFileEntry(
        classname=fields.classname,
        import_path=fields.import_path,
        header_path=fields.header_path,
        source_path=fields.source_path,
        user_defined=fields.user_defined,
        namespace=fields.namespace,
        impl_header_path=fields.impl_header_path,
        impl_import_path=fields.impl_import_path,
    )


def _module_file(role: str, raw: object, language: Language, base_dir: Path) -> FileEntry:
    fields = _checked_module_fields(role, raw, language, base_dir)
    return FileEntry(classname=fields.classname, import_path=fields.import_path, path=fields.path)


def _module_user_file(role: str, raw: object, language: Language, base_dir: Path) -> UserFileEntry:
    fields = _checked_module_fields(role, raw, language, base_dir)
    if fields.user_defined is None:
        raise ParseFail(f"files.{role}.user-defined must be a boolean")
    return UserFileEntry(
        classname=fields.classname,
        import_path=fields.import_path,
        path=fields.path,
        user_defined=fields.user_defined,
    )


def _parse_code_style(style_raw: dict[str, Any], errors: list[Issue]) -> CodeStyle | None:
    style_unknown = set(style_raw) - set(CODESTYLE_KEYS)
    if style_unknown:
        errors.append(Issue.error(f"generation.codestyle: unknown keys {sorted(style_unknown)}"))
    missing_style = [key for key in CODESTYLE_KEYS if key not in style_raw]
    if missing_style:
        errors.append(Issue.error(f"generation.codestyle missing keys: {missing_style}"))
    style_fields: dict[str, IdentStyle] = {}
    allowed = ", ".join(s.value for s in IdentStyle)
    for key in CODESTYLE_KEYS:
        if key not in style_raw:
            continue
        try:
            raw_style = require_str(style_raw[key], f"generation.codestyle.{key}")
            style_fields[key] = IdentStyle(raw_style)
        except ParseFail as e:
            errors.append(Issue.error(e.message))
        except ValueError:
            errors.append(Issue.error(f"generation.codestyle.{key} must be one of: {allowed}"))
    if len(style_fields) != len(CODESTYLE_KEYS):
        return None
    return CodeStyle(**style_fields)


def _parse_language(lang_raw: object) -> Language:
    if not isinstance(lang_raw, str):
        raise ParseFail("generation.language must be a string")
    try:
        return Language(lang_raw.strip())
    except ValueError as e:
        allowed = ", ".join(lang.value for lang in Language)
        raise ParseFail(f"generation.language must be one of: {allowed}") from e


def _parse_prefix(generation: dict[str, Any]) -> str:
    if "prefix" not in generation:
        return DEFAULT_NAME_PREFIX
    return require_str(generation["prefix"], "generation.prefix")


def _parse_participants(raw: object, errors: list[Issue]) -> tuple[str, str] | None:
    try:
        participants = require_mapping(raw, "participants")
    except ParseFail as e:
        errors.append(Issue.error(e.message))
        return None
    p_unknown = set(participants) - {"self", "remote"}
    if p_unknown:
        errors.append(Issue.error(f"participants: unknown keys {sorted(p_unknown)}"))
    if "self" not in participants or "remote" not in participants:
        errors.append(Issue.error("participants requires self and remote"))
        return None
    try:
        self_p = require_str(participants["self"], "participants.self").lower()
        remote_p = require_str(participants["remote"], "participants.remote").lower()
    except ParseFail as e:
        errors.append(Issue.error(e.message))
        return None
    if self_p == remote_p:
        errors.append(Issue.error("participants.self and participants.remote must differ"))
        return None
    return self_p, remote_p


def _parse_files(raw: object, errors: list[Issue]) -> dict[str, Any] | None:
    try:
        files_raw = require_mapping(raw, "generation.files")
    except ParseFail as e:
        errors.append(Issue.error(e.message))
        return None
    missing_roles = [role for role in FILE_ROLES if role not in files_raw]
    if missing_roles:
        errors.append(Issue.error(f"generation.files missing roles: {missing_roles}"))
    extra_roles = sorted(set(files_raw) - set(FILE_ROLES))
    if extra_roles:
        errors.append(Issue.error(f"generation.files unknown roles: {extra_roles}"))
    return files_raw


def _parse_file_entry(role: str, raw: object, language: Language, base_dir: Path) -> FileEntry | UserFileEntry | CppEndpointConfig.FileEntry | CppEndpointConfig.UserFileEntry:
    if language is Language.CPP:
        if role in USER_DEFINED_ROLES:
            return _cpp_user_file(role, raw, base_dir)
        return _cpp_file(role, raw, base_dir)
    if role in USER_DEFINED_ROLES:
        return _module_user_file(role, raw, language, base_dir)
    return _module_file(role, raw, language, base_dir)


def _parse_role[T](errors: list[Issue], parse: Callable[[], T]) -> T | None:
    try:
        return parse()
    except ParseFail as e:
        errors.append(Issue.error(e.message))
        return None


def parse_endpoint_config(path: Path) -> tuple[EndpointConfig | None, list[Issue]]:
    issues: list[Issue] = []
    path = path.resolve()
    base_dir = path.parent
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except OSError as e:
        return None, [Issue.error(f"cannot read {path}: {e}")]
    except yaml.YAMLError as e:
        return None, [Issue.error(f"invalid YAML in {path}: {e}")]

    try:
        root = require_mapping(raw, "endpoint root")
    except ParseFail as e:
        return None, [Issue.error(e.message)]

    unknown = set(root) - {"api", "participants", "generation"}
    if unknown:
        issues.append(Issue.error(f"unknown top-level keys: {sorted(unknown)}"))
    for req in ("api", "participants", "generation"):
        if req not in root:
            issues.append(Issue.error(f"missing required key {req!r}"))

    api = None
    if "api" in root:
        try:
            api = _resolve_path(base_dir, require_str(root["api"], "api"))
        except ParseFail as e:
            issues.append(Issue.error(e.message))

    participants = _parse_participants(root["participants"], issues) if "participants" in root else None

    generation = None
    if "generation" in root:
        try:
            generation = require_mapping(root["generation"], "generation")
        except ParseFail as e:
            issues.append(Issue.error(e.message))

    language = None
    name_prefix = DEFAULT_NAME_PREFIX
    code_style = None
    files_raw = None
    if generation is not None:
        g_unknown = set(generation) - {"language", "files", "codestyle", "prefix"}
        if g_unknown:
            issues.append(Issue.error(f"generation: unknown keys {sorted(g_unknown)}"))
        if "language" not in generation or "files" not in generation or "codestyle" not in generation:
            issues.append(Issue.error("generation requires language, files, and codestyle"))
        if "language" in generation:
            try:
                language = _parse_language(generation["language"])
            except ParseFail as e:
                issues.append(Issue.error(e.message))
        if "prefix" in generation:
            try:
                name_prefix = _parse_prefix(generation)
            except ParseFail as e:
                issues.append(Issue.error(e.message))
        if "codestyle" in generation:
            try:
                code_style = _parse_code_style(require_mapping(generation["codestyle"], "generation.codestyle"), issues)
            except ParseFail as e:
                issues.append(Issue.error(e.message))
        if "files" in generation:
            files_raw = _parse_files(generation["files"], issues)

    parsed_files: dict[str, Any] = {}
    if language is not None and files_raw is not None:
        for role in FILE_ROLES:
            if role not in files_raw:
                continue
            parsed = _parse_role(issues, lambda role=role: _parse_file_entry(role, files_raw[role], language, base_dir))
            if parsed is not None:
                parsed_files[role] = parsed

    if issues or api is None or participants is None or language is None or code_style is None or len(parsed_files) != len(FILE_ROLES):
        return None, issues

    self_p, remote_p = participants
    shared = {
        "source_path": path,
        "api": api,
        "self_participant": self_p,
        "remote_participant": remote_p,
        "code_style": code_style,
        "name_prefix": name_prefix,
    }
    if language is Language.CPP:
        return CppEndpointConfig(
            **shared,
            outbound_api=parsed_files["outbound-api"],
            inbound_api=parsed_files["inbound-api"],
            connector=parsed_files["connector"],
            codec=parsed_files["codec"],
            types=parsed_files["types"],
            frpc_config=parsed_files["frpc_config"],
        ), issues

    config_cls = MODULE_CONFIGS.get(language)
    if config_cls is None:
        issues.append(Issue.error(f"unsupported language {language}"))
        return None, issues
    return config_cls(
        **shared,
        outbound_api=parsed_files["outbound-api"],
        inbound_api=parsed_files["inbound-api"],
        connector=parsed_files["connector"],
        codec=parsed_files["codec"],
        types=parsed_files["types"],
        frpc_config=parsed_files["frpc_config"],
    ), issues
