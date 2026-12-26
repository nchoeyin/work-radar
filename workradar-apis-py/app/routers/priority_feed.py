from typing import Literal

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.priority_feed import PriorityFeedOut
from app.services.priority_feed_service import get_priority_feed

router = APIRouter(prefix="/api/priority-feed", tags=["priority-feed"])

FilterValue = Literal["all", "needs_attention", "blocked", "top_work"]


@router.get(
    "",
    response_model=PriorityFeedOut,
    summary="List the priority feed",
    description="Every flagged and planned work item, ranked by urgency/severity/age. Counts in "
    "the response always cover all four filters, regardless of which one is selected.",
)
def read_priority_feed(
    filter: FilterValue = Query("all", description="Which subset of items to return."),
    db: Session = Depends(get_db),
) -> PriorityFeedOut:
    return get_priority_feed(db, filter)
