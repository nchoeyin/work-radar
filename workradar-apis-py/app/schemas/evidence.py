from datetime import datetime

from pydantic import Field

from app.schemas.common import CamelModel, PersonOut


class JiraDetail(CamelModel):
    issue_type: str = Field(description="e.g. Bug, Story, Task, Incident.")
    status: str = Field(description="e.g. Open, In Progress, In Review, Blocked, Done.")
    priority: str = Field(description="e.g. Highest, High, Medium, Low.")
    assignee: str
    reporter: str
    labels: list[str]


class GithubDetail(CamelModel):
    pr_number: int
    branch: str
    base_branch: str
    state: str = Field(description="e.g. draft, open, merged.")
    reviewers: list[str]
    files_changed: int
    additions: int
    deletions: int
    ci_status: str = Field(description="e.g. passing, failing, pending.")


class SlackReaction(CamelModel):
    emoji: str
    count: int


class SlackDetail(CamelModel):
    channel: str
    thread_reply_count: int
    reactions: list[SlackReaction]


class EmailDetail(CamelModel):
    subject: str
    from_address: str
    to_addresses: list[str]
    cc_addresses: list[str]


class EvidenceOut(CamelModel):
    id: int
    source: str = Field(description="One of: jira, github, slack, email.")
    title: str
    excerpt: str
    author: PersonOut | None = Field(default=None, description="Null for records authored externally.")
    occurred_at: datetime
    url: str = Field(description="Link to the record in its source tool.")
    work_item_id: int | None = Field(default=None, description="Null if this record isn't linked to a work item.")
    details: JiraDetail | GithubDetail | SlackDetail | EmailDetail | None = Field(
        default=None, description="Source-specific fields; shape depends on `source`."
    )
