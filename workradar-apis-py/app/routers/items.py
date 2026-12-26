from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.item import ItemDetailOut
from app.services.item_service import ItemNotFoundError, get_item_detail

router = APIRouter(prefix="/api/items", tags=["items"])


@router.get(
    "/{item_id}",
    response_model=ItemDetailOut,
    summary="Get one work item",
    description="Severity, age, AI summary with a suggested next step, every piece of evidence "
    "across Jira/GitHub/Slack/email, and the side-panel metadata (flag rule, owner, reviewer, "
    "affected people, blocker, timeline).",
    responses={404: {"description": "No work item with that id."}},
)
def read_item(
    item_id: int = Path(description="The work item's numeric id."),
    db: Session = Depends(get_db),
) -> ItemDetailOut:
    try:
        return get_item_detail(db, item_id)
    except ItemNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
