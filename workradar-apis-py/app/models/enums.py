import enum


class Source(str, enum.Enum):
    jira = "jira"
    github = "github"
    slack = "slack"
    email = "email"


class Severity(str, enum.Enum):
    critical = "critical"
    high = "high"
    medium = "medium"


class SyncState(str, enum.Enum):
    ok = "ok"
    error = "error"
