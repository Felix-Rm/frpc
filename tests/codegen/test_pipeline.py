from frpc.codegen.pipeline import emit_steps
from frpc.issue import Issue


def test_emit_steps_accumulates_warnings_and_stops_on_error():
    calls: list[str] = []

    def warn() -> list[Issue]:
        calls.append("warn")
        return [Issue.warning("note")]

    def fail() -> list[Issue]:
        calls.append("fail")
        return [Issue.error("boom")]

    def later() -> list[Issue]:
        calls.append("later")
        return []

    issues = emit_steps((warn, fail, later))
    assert calls == ["warn", "fail"]
    assert issues == [Issue.warning("note"), Issue.error("boom")]


def test_emit_steps_runs_every_step_when_clean():
    issues = emit_steps((lambda: [Issue.warning("a")], lambda: []))
    assert issues == [Issue.warning("a")]
