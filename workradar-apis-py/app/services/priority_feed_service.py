from sqlalchemy.orm import Session

from app.models.work_item import WorkItem
from app.schemas.priority_feed import PriorityFeedCountsOut, PriorityFeedItemOut, PriorityFeedOut
from app.services.common import age_hours, build_source_links, person_out

_SEVERITY_WEIGHT = {"critical": 0, "high": 1, "medium": 2}


def _reason_for(item: WorkItem) -> str:
    if item.attention_reason:
        return item.attention_reason
    if item.is_blocked and item.blocked_reason:
        return item.blocked_reason
    if item.top_work_reason:
        return item.top_work_reason
    return "Planned work, no immediate risk."


def _sort_key(item: WorkItem) -> tuple:
    severity = item.severity.value if item.severity else None
    return (
        0 if item.is_blocked else 1,
        _SEVERITY_WEIGHT.get(severity, 3),
        item.top_work_rank if item.top_work_rank else 99,
        -age_hours(item.created_at),
    )


def get_priority_feed(db: Session, filter: str) -> PriorityFeedOut:
    all_items = db.query(WorkItem).all()
    needs_attention = [i for i in all_items if i.attention_reason]
    blocked = [i for i in all_items if i.is_blocked]
    top_work = [i for i in all_items if i.top_work_rank]

    if filter == "needs_attention":
        selected = needs_attention
    elif filter == "blocked":
        selected = blocked
    elif filter == "top_work":
        selected = top_work
    else:
        selected = all_items

    selected = sorted(selected, key=_sort_key)

    items = [
        PriorityFeedItemOut(
            id=item.id,
            rank=idx + 1,
            severity=item.severity.value if item.severity else None,
            is_blocked=item.is_blocked,
            key=item.key,
            title=item.title,
            reason=_reason_for(item),
            owner=person_out(item.owner),
            sources=build_source_links(item.evidence),
            age_hours=age_hours(item.created_at),
        )
        for idx, item in enumerate(selected)
    ]

    return PriorityFeedOut(
        filter=filter,
        counts=PriorityFeedCountsOut(
            all=len(all_items),
            needs_attention=len(needs_attention),
            blocked=len(blocked),
            top_work=len(top_work),
        ),
        items=items,
    )
