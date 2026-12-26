from datetime import datetime

from pydantic import Field

from app.schemas.common import CamelModel


class SyncStatusOut(CamelModel):
    source: str = Field(description="One of: jira, github, slack, email.")
    status: str = Field(description="ok or error.")
    last_synced_at: datetime
    age_minutes: int = Field(description="Minutes since last_synced_at.")
    error_message: str | None = Field(default=None, description="Set when status is error.")
