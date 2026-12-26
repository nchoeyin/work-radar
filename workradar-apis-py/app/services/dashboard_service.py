from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from app.models.activity import ActivityEvent
from app.models.work_item import WorkItem
from app.schemas.common import AiContentOut
from app.schemas.dashboard import (
    ActivityItemOut,
    BlockedItemOut,
    DashboardOut,
    NeedsAttentionItemOut,
    TileCountsOut,
    TopWorkItemOut,
)
from app.seed.data import MANAGER_NAME
from app.services import ai_service
from app.services.common import age_hours, build_source_links, person_out
from app.services.sync_service import get_sync_statuses

SPRINT_DAY_LABEL = "Sprint day 7 of 10"

_SEVERITY_ORDER = {"critical": 0, "high": 1, "medium": 2}

_briefing_cache: dict = {"text": None, "generated_at": None, "available": False, "error_message": None}


def _refresh_briefing(needs_attention: list[WorkItem], blocked: list[WorkItem], top_work: list[WorkItem]) -> None:
    try:
        text = ai_service.generate_daily_briefing(needs_attention, blocked, top_work)
        _briefing_cache.update(text=text, generated_at=datetime.utcnow(), available=True, error_message=None)
    except ai_service.AiUnavailableError as exc:
        _briefing_cache.update(text=None, generated_at=datetime.utcnow(), available=False, error_message=exc.message)


def get_dashboard(db: Session, force_refresh: bool = False) -> DashboardOut:
    needs_attention_items = db.query(WorkItem).filter(WorkItem.attention_reason.isnot(None)).all()
    needs_attention_items.sort(
        key=lambda i: (_SEVERITY_ORDER.get(i.severity.value if i.severity else "medium", 3), -age_hours(i.created_at))
    )

    blocked_items = db.query(WorkItem).filter(WorkItem.is_blocked.is_(True)).all()
    blocked_items.sort(key=lambda i: -(age_hours(i.blocked_since) if i.blocked_since else 0))

    top_work_items = (
        db.query(WorkItem).filter(WorkItem.top_work_rank.isnot(None)).order_by(WorkItem.top_work_rank.asc()).all()
    )

    if force_refresh or _briefing_cache["generated_at"] is None:
        _refresh_briefing(needs_attention_items, blocked_items, top_work_items)

    since = datetime.utcnow() - timedelta(hours=24)
    activity_all = (
        db.query(ActivityEvent).filter(ActivityEvent.occurred_at >= since).order_by(ActivityEvent.occurred_at.desc()).all()
    )

    blocked_owner_ids = {item.owner_id for item in blocked_items}

    return DashboardOut(
        greeting_name=MANAGER_NAME,
        today=datetime.utcnow(),
        sprint_day=SPRINT_DAY_LABEL,
        last_updated_at=datetime.utcnow(),
        briefing=AiContentOut(
            text=_briefing_cache["text"],
            generated_at=_briefing_cache["generated_at"],
            available=_briefing_cache["available"],
            error_message=_briefing_cache["error_message"],
        ),
        tiles=TileCountsOut(
            needs_attention=len(needs_attention_items),
            people_blocked=len(blocked_owner_ids),
            top_work=len(top_work_items),
            updates_since_yesterday=len(activity_all),
        ),
        needs_attention=[
            NeedsAttentionItemOut(
                id=item.id,
                key=item.key,
                title=item.title,
                severity=item.severity.value,
                reason=item.attention_reason,
                owner=person_out(item.owner),
                sources=build_source_links(item.evidence),
                age_hours=age_hours(item.created_at),
            )
            for item in needs_attention_items
        ],
        top_work=[
            TopWorkItemOut(
                id=item.id,
                key=item.key,
                rank=item.top_work_rank,
                title=item.title,
                reason=item.top_work_reason,
                owner=person_out(item.owner),
                severity=item.severity.value if item.severity else None,
                sources=build_source_links(item.evidence),
            )
            for item in top_work_items
        ],
        blocked=[
            BlockedItemOut(
                id=item.id,
                key=item.key,
                title=item.title,
                owner=person_out(item.owner),
                age_hours=age_hours(item.blocked_since) if item.blocked_since else 0,
                blocked_reason=item.blocked_reason,
                unblocker=person_out(item.unblocker),
                sources=build_source_links(item.evidence),
            )
            for item in blocked_items
        ],
        activity=[
            ActivityItemOut(
                id=event.id,
                occurred_at=event.occurred_at,
                source=event.source.value,
                description=event.description,
                actor=person_out(event.actor),
                url=event.url,
                work_item_id=event.work_item_id,
            )
            for event in activity_all[:12]
        ],
        sync_statuses=get_sync_statuses(db),
    )
