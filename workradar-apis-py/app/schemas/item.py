from datetime import datetime

from app.schemas.common import AiContentOut, CamelModel, PersonOut
from app.schemas.evidence import EvidenceOut

__all__ = ["EvidenceOut", "ItemAiOut", "ItemDetailOut", "ItemSidePanelOut"]


class ItemAiOut(AiContentOut):
    next_step: str | None = None


class ItemSidePanelOut(CamelModel):
    flag_rule: str | None = None
    owner: PersonOut
    reviewer: PersonOut | None = None
    affected: list[PersonOut]
    unblocker: PersonOut | None = None
    blocked_reason: str | None = None
    blocked_since: datetime | None = None
    timeline: list[EvidenceOut]


class ItemDetailOut(CamelModel):
    id: int
    key: str
    title: str
    component: str
    severity: str | None = None
    is_blocked: bool
    age_hours: float
    created_at: datetime
    ai: ItemAiOut
    evidence: list[EvidenceOut]
    side_panel: ItemSidePanelOut
