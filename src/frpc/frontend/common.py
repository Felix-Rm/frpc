from typing import Any


class ParseFail(Exception):
    def __init__(self, message: str):
        self.message = message


def require_mapping(value: object, ctx: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ParseFail(f"{ctx} must be a mapping")
    return value


def require_str(value: object, ctx: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ParseFail(f"{ctx} must be a non-empty string")
    return value.strip()


def require_keys(mapping: dict[str, Any], expected: set[str], ctx: str) -> None:
    keys = set(mapping)
    missing = expected - keys
    if missing:
        raise ParseFail(f"{ctx}: missing required keys {sorted(missing)}")
    extra = keys - expected
    if extra:
        raise ParseFail(f"{ctx}: unknown keys {sorted(extra)}")
