from pydantic import Field

from app.schemas.common import CamelModel, PersonOut, SourceLinkOut


class PriorityFeedItemOut(CamelModel):
    id: int
    rank: int = Field(description="1-based rank within the selected filter.")
    severity: str | None = Field(default=None, description="critical, high, medium, or null.")
    is_blocked: bool
    key: str
    title: str
    reason: str = Field(description="Why this item is flagged or what it's for.")
    owner: PersonOut
    sources: list[SourceLinkOut]
    age_hours: float


class PriorityFeedCountsOut(CamelModel):
    all: int = Field(description="Total distinct flagged/planned items, independent of filter.")
    needs_attention: int
    blocked: int
    top_work: int


class PriorityFeedOut(CamelModel):
    filter: str = Field(description="The filter that was applied: all, needs_attention, blocked, or top_work.")
    counts: PriorityFeedCountsOut = Field(description="Always covers all four filters, regardless of `filter`.")
    items: list[PriorityFeedItemOut]
