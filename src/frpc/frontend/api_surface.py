import re
from pathlib import Path
from typing import Any

import yaml

from frpc.config import (
    ApiAlternative,
    ApiDataType,
    ApiEntry,
    ApiEnum,
    ApiLeaf,
    ApiNamespace,
    ApiStruct,
    ApiSurface,
)
from frpc.frontend.common import ParseFail, require_mapping
from frpc.issue import Issue

VERSION_RE_PATTERN = r"^[0-9]+\.[0-9]+\.[0-9]+$"


def _warn_case(name: str, warnings: list[Issue], kind: str) -> str:
    if any(c.isupper() for c in name):
        warnings.append(Issue.warning(f"{kind} {name!r} contains uppercase; normalizing to lowercase"))
    return name.lower()


def _has_errors(issues: list[Issue]) -> bool:
    return any(issue.severity is Issue.Severity.ERROR for issue in issues)


def _parse_data_type(raw_name: str, body: Any, warnings: list[Issue]) -> tuple[str, ApiDataType]:
    if not isinstance(raw_name, str):
        raise ParseFail("data_types keys must be strings")
    name = _warn_case(raw_name, warnings, "data type")
    entry = require_mapping(body, f"data_types.{raw_name}")
    kind = entry.get("kind")
    if kind not in {"struct", "enum", "alternative"}:
        raise ParseFail(f"data_types.{name}: kind must be struct|enum|alternative")
    extra = set(entry) - {"kind", "fields", "variants"}
    if extra:
        raise ParseFail(f"data_types.{name}: unknown keys {sorted(extra)}")

    if kind == "struct":
        fields_raw = require_mapping(entry.get("fields"), f"data_types.{name}.fields")
        fields: list[tuple[str, str]] = []
        seen: set[str] = set()
        for fname, ftype in fields_raw.items():
            if not isinstance(fname, str) or not isinstance(ftype, str):
                raise ParseFail(f"data_types.{name}: fields must be string -> string")
            fn = _warn_case(fname, warnings, "field")
            if fn in seen:
                raise ParseFail(f"data_types.{name}: duplicate field {fn!r}")
            seen.add(fn)
            fields.append((fn, ftype.strip()))
        return name, ApiStruct(name=name, fields=fields)

    if kind == "enum":
        variants_raw = entry.get("variants")
        if not isinstance(variants_raw, list) or not variants_raw:
            raise ParseFail(f"data_types.{name}: enum variants must be a non-empty list")
        variants: list[str] = []
        seen_v: set[str] = set()
        for v in variants_raw:
            if not isinstance(v, str):
                raise ParseFail(f"data_types.{name}: enum variants must be strings")
            vn = _warn_case(v, warnings, "enum variant")
            if vn in seen_v:
                raise ParseFail(f"data_types.{name}: duplicate variant {vn!r}")
            seen_v.add(vn)
            variants.append(vn)
        return name, ApiEnum(name=name, variants=variants)

    variants_map = require_mapping(entry.get("variants"), f"data_types.{name}.variants")
    variants_alt: list[tuple[str, str]] = []
    seen_a: set[str] = set()
    for vname, vtype in variants_map.items():
        if not isinstance(vname, str) or not isinstance(vtype, str):
            raise ParseFail(f"data_types.{name}: alternative variants must be string -> string")
        vn = _warn_case(vname, warnings, "alternative variant")
        if vn in seen_a:
            raise ParseFail(f"data_types.{name}: duplicate variant {vn!r}")
        seen_a.add(vn)
        variants_alt.append((vn, vtype.strip()))
    if not variants_alt:
        raise ParseFail(f"data_types.{name}: alternative needs at least one variant")
    return name, ApiAlternative(name=name, variants=variants_alt)


def _parse_data_types(raw: Any, warnings: list[Issue], errors: list[Issue]) -> dict[str, ApiDataType]:
    if raw is None:
        return {}
    try:
        mapping = require_mapping(raw, "data_types")
    except ParseFail as e:
        errors.append(Issue.error(e.message))
        return {}
    result: dict[str, ApiDataType] = {}
    for raw_name, body in mapping.items():
        try:
            name, data_type = _parse_data_type(raw_name, body, warnings)
        except ParseFail as e:
            errors.append(Issue.error(e.message))
            continue
        if name in result:
            errors.append(Issue.error(f"duplicate data type {name!r}"))
            continue
        result[name] = data_type
    return result


def _parse_leaf(item: dict[str, Any], index: int, participants: set[str], warnings: list[Issue]) -> ApiLeaf:
    keys = set(item)
    if "name" not in keys:
        raise ParseFail(f"api entry #{index}: expected leaf (name) or namespace")
    unknown = keys - {"name", "from", "to", "args", "returns", "oneway", "timeout"}
    if unknown:
        raise ParseFail(f"leaf unknown keys: {sorted(unknown)}")
    for req in ("name", "from", "to", "args"):
        if req not in item:
            raise ParseFail(f"leaf missing required key {req!r}")

    name = _warn_case(str(item["name"]), warnings, "rpc name")
    frm = _warn_case(str(item["from"]), warnings, "participant")
    to = _warn_case(str(item["to"]), warnings, "participant")
    if frm not in participants:
        raise ParseFail(f"rpc {name}: from {frm!r} is not a participant")
    if to not in participants:
        raise ParseFail(f"rpc {name}: to {to!r} is not a participant")
    if frm == to:
        raise ParseFail(f"rpc {name}: from and to must differ")

    has_returns = "returns" in item
    has_oneway = "oneway" in item
    if has_returns == has_oneway:
        raise ParseFail(f"rpc {name}: exactly one of returns or oneway: true is required")

    oneway = False
    returns: str | None = None
    if has_oneway:
        if item["oneway"] is not True:
            raise ParseFail(f"rpc {name}: oneway must be boolean true")
        oneway = True
        if "timeout" in item:
            raise ParseFail(f"rpc {name}: timeout is not allowed on oneway")
    else:
        if not isinstance(item["returns"], str):
            raise ParseFail(f"rpc {name}: returns must be a string")
        returns = item["returns"].strip()

    timeout_ms: int | None = None
    if "timeout" in item:
        t = item["timeout"]
        if not isinstance(t, int) or isinstance(t, bool) or t < 0:
            raise ParseFail(f"rpc {name}: timeout must be a non-negative integer (ms)")
        timeout_ms = t

    args_raw = item["args"]
    if args_raw is None:
        args_raw = {}
    args_map = require_mapping(args_raw, f"rpc {name} args")
    args: list[tuple[str, str]] = []
    seen_args: set[str] = set()
    for aname, atype in args_map.items():
        if not isinstance(aname, str) or not isinstance(atype, str):
            raise ParseFail(f"rpc {name}: args must be string -> string")
        an = _warn_case(aname, warnings, "arg")
        if an in seen_args:
            raise ParseFail(f"rpc {name}: duplicate arg {an!r}")
        seen_args.add(an)
        args.append((an, atype.strip()))

    return ApiLeaf(
        name=name,
        from_participant=frm,
        to_participant=to,
        args=args,
        returns=returns,
        oneway=oneway,
        timeout_ms=timeout_ms,
    )


def _parse_api_list(entries: Any, participants: set[str], warnings: list[Issue], errors: list[Issue]) -> list[ApiEntry]:
    if not isinstance(entries, list):
        errors.append(Issue.error("api must be a list"))
        return []
    out: list[ApiEntry] = []
    for i, entry in enumerate(entries):
        try:
            item = require_mapping(entry, f"api entry #{i}")
            keys = set(item)
            if "namespace" in keys:
                unknown = keys - {"namespace", "api"}
                if unknown:
                    raise ParseFail(f"namespace entry unknown keys: {sorted(unknown)}")
                if "api" not in item:
                    raise ParseFail("namespace entry requires api")
                ns_raw = item["namespace"]
                if not isinstance(ns_raw, str):
                    raise ParseFail("namespace must be a string")
                ns = _warn_case(ns_raw, warnings, "namespace")
                out.append(ApiNamespace(name=ns, entries=_parse_api_list(item["api"], participants, warnings, errors)))
                continue
            out.append(_parse_leaf(item, i, participants, warnings))
        except ParseFail as e:
            errors.append(Issue.error(e.message))
    return out


def parse_api_surface(path: Path) -> tuple[ApiSurface | None, list[Issue]]:
    warnings: list[Issue] = []
    errors: list[Issue] = []
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except OSError as e:
        return None, [Issue.error(f"cannot read {path}: {e}")]
    except yaml.YAMLError as e:
        return None, [Issue.error(f"invalid YAML in {path}: {e}")]

    if not isinstance(raw, dict):
        return None, [Issue.error("config root must be a mapping")]

    unknown = set(raw) - {"version", "participants", "data_types", "api"}
    if unknown:
        errors.append(Issue.error(f"unknown top-level keys: {sorted(unknown)}"))

    version = raw.get("version")
    if not isinstance(version, str) or not re.match(VERSION_RE_PATTERN, version):
        errors.append(Issue.error('version must be a string matching MAJOR.MINOR.PATCH (e.g. "1.0.0")'))
        version = ""

    participants_raw = raw.get("participants")
    participants: set[str] = set()
    if not isinstance(participants_raw, list) or not participants_raw:
        errors.append(Issue.error("participants must be a non-empty list"))
    else:
        for p in participants_raw:
            if not isinstance(p, str):
                errors.append(Issue.error("participants must be strings"))
                continue
            pn = _warn_case(p, warnings, "participant")
            if pn in participants:
                errors.append(Issue.error(f"duplicate participant {pn!r}"))
                continue
            participants.add(pn)

    data_types = _parse_data_types(raw.get("data_types"), warnings, errors)
    api: list[ApiEntry] = []
    if "api" not in raw:
        errors.append(Issue.error("api is required"))
    else:
        api = _parse_api_list(raw["api"], participants, warnings, errors)

    issues = [*warnings, *errors]
    if _has_errors(issues):
        return None, issues
    return ApiSurface(
        version=version,
        participants=participants,
        data_types=data_types,
        api=api,
    ), issues
