from dataclasses import dataclass
from enum import StrEnum


@dataclass(frozen=True, slots=True)
class Issue:
    class Severity(StrEnum):
        WARNING = "warning"
        ERROR = "error"

    severity: Severity
    message: str

    @staticmethod
    def warning(message: str) -> Issue:
        return Issue(Issue.Severity.WARNING, message)

    @staticmethod
    def error(message: str) -> Issue:
        return Issue(Issue.Severity.ERROR, message)
