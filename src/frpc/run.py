import argparse
import sys
from pathlib import Path

from frpc.codegen.backends.cpp.emit import Emitter as CppEmitter
from frpc.codegen.backends.javascript.emit import Emitter as JavascriptEmitter
from frpc.codegen.backends.python.emit import Emitter as PythonEmitter
from frpc.codegen.backends.typescript.emit import Emitter as TypescriptEmitter
from frpc.config import (
    CppEndpointConfig,
    JavascriptEndpointConfig,
    PythonEndpointConfig,
    TypescriptEndpointConfig,
)
from frpc.frontend.api_surface import parse_api_surface
from frpc.frontend.endpoint_config import parse_endpoint_config
from frpc.ir.build import build_ir
from frpc.issue import Issue


def check_issues(issues: list[Issue]) -> bool:
    has_errors = False
    for issue in issues:
        match issue.severity:
            case Issue.Severity.WARNING:
                print(f"warning: {issue.message}", file=sys.stderr)
            case Issue.Severity.ERROR:
                print(f"error: {issue.message}", file=sys.stderr)
                has_errors = True
    return has_errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="frpc-generate", description="Generate frpc artifacts from an endpoint YAML")
    parser.add_argument("endpoint", type=Path, help="path to endpoint.yml")
    args = parser.parse_args(argv)

    endpoint, issues = parse_endpoint_config(args.endpoint)
    if check_issues(issues) or endpoint is None:
        return 1

    surface, issues = parse_api_surface(endpoint.api)
    if check_issues(issues) or surface is None:
        return 1

    ir, issues = build_ir(surface, endpoint.self_participant, endpoint.remote_participant)
    if check_issues(issues) or ir is None:
        return 1

    match endpoint:
        case CppEndpointConfig():
            issues = CppEmitter().emit(endpoint, ir)
        case PythonEndpointConfig():
            issues = PythonEmitter().emit(endpoint, ir)
        case TypescriptEndpointConfig():
            issues = TypescriptEmitter().emit(endpoint, ir)
        case JavascriptEndpointConfig():
            issues = JavascriptEmitter().emit(endpoint, ir)

    if check_issues(issues):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
