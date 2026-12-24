from collections.abc import Callable, Iterable

from frpc.codegen.common import has_errors
from frpc.issue import Issue

EmitStep = Callable[[], list[Issue]]


def emit_steps(steps: Iterable[EmitStep]) -> list[Issue]:
    issues: list[Issue] = []
    for step in steps:
        step_issues = step()
        issues.extend(step_issues)
        if has_errors(step_issues):
            return issues
    return issues
