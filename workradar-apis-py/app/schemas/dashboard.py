from datetime import datetime

from pydantic import Field

from app.schemas.common import AiContentOut, CamelModel, PersonOut, SourceLinkOut
from app.schemas.sync_status import SyncStatusOut


class TileCountsOut(CamelModel):
    needs_attention: int = Field(description="Count of items in `needsAttention`.")
    people_blocked: int = Field(description="Distinct people currently blocked (not item count).")
    top_work: int = Field(description="Count of items in `topWork`.")
    updates_since_yesterday: int = Field(description="Activity events in the last 24 hours.")


class NeedsAttentionItemOut(CamelModel):
    id: int
    key: str
    title: str
    severity: str
    reason: str
    owner: PersonOut
    sources: list[SourceLinkOut]
    age_hours: float


class TopWorkItemOut(CamelModel):
    id: int
    key: str
    rank: int
    title: str
    reason: str
    owner: PersonOut
    severity: str | None = None
    sources: list[SourceLinkOut]


class BlockedItemOut(CamelModel):
    id: int
    key: str
    title: str
    owner: PersonOut
    age_hours: float
    blocked_reason: str
    unblocker: PersonOut | None = None
    sources: list[SourceLinkOut]


class ActivityItemOut(CamelModel):
    id: int
    occurred_at: datetime
    source: str
    description: str
    actor: PersonOut
    url: str
    work_item_id: int | None = None


class DashboardOut(CamelModel):
    greeting_name: str
    today: datetime
    sprint_day: str
    last_updated_at: datetime
    briefing: AiContentOut
    tiles: TileCountsOut
    needs_attention: list[NeedsAttentionItemOut]
    top_work: list[TopWorkItemOut]
    blocked: list[BlockedItemOut]
    activity: list[ActivityItemOut]
    sync_statuses: list[SyncStatusOut]
