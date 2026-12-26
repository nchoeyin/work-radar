from datetime import datetime

from sqlalchemy.orm import Session

from app.models.work_item import WorkItem
from app.schemas.item import ItemAiOut, ItemDetailOut, ItemSidePanelOut
from app.services import ai_service
from app.services.common import age_hours, evidence_out, person_out

_item_ai_cache: dict[int, dict] = {}


class ItemNotFoundError(Exception):
    pass


def _refresh_item_ai(item: WorkItem) -> dict:
    try:
        summary, next_step = ai_service.generate_item_summary(item)
        return {
            "text": summary,
            "next_step": next_step,
            "generated_at": datetime.utcnow(),
            "available": True,
            "error_message": None,
        }
    except ai_service.AiUnavailableError as exc:
        return {
            "text": None,
            "next_step": None,
            "generated_at": datetime.utcnow(),
            "available": False,
            "error_message": exc.message,
        }


def get_item_detail(db: Session, item_id: int, force_refresh: bool = False) -> ItemDetailOut:
    item = db.query(WorkItem).filter(WorkItem.id == item_id).one_or_none()
    if item is None:
        raise ItemNotFoundError(f"Work item {item_id} not found")

    cache = _item_ai_cache.get(item_id)
    if force_refresh or cache is None:
        cache = _refresh_item_ai(item)
        _item_ai_cache[item_id] = cache

    evidence_list = [evidence_out(evidence) for evidence in sorted(item.evidence, key=lambda e: e.occurred_at)]

    return ItemDetailOut(
        id=item.id,
        key=item.key,
        title=item.title,
        component=item.component,
        severity=item.severity.value if item.severity else None,
        is_blocked=item.is_blocked,
        age_hours=age_hours(item.created_at),
        created_at=item.created_at,
        ai=ItemAiOut(
            text=cache["text"],
            next_step=cache["next_step"],
            generated_at=cache["generated_at"],
            available=cache["available"],
            error_message=cache["error_message"],
        ),
        evidence=evidence_list,
        side_panel=ItemSidePanelOut(
            flag_rule=item.flag_rule,
            owner=person_out(item.owner),
            reviewer=person_out(item.reviewer),
            affected=[person_out(link.person) for link in item.affected],
            unblocker=person_out(item.unblocker),
            blocked_reason=item.blocked_reason,
            blocked_since=item.blocked_since,
            timeline=evidence_list,
        ),
    )
