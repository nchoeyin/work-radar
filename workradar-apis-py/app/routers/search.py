from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.search import SearchOut
from app.services.search_service import get_search

router = APIRouter(prefix="/api/search", tags=["search"])


@router.get(
    "",
    response_model=SearchOut,
    summary="Search across all sources",
    description="Case-insensitive match over evidence titles/excerpts from Jira, GitHub, Slack "
    "and email, plus a short AI-generated answer grounded in the matched records.",
)
def read_search(
    q: str = Query("", description="Search text, e.g. 'refund'."),
    sources: str | None = Query(
        default=None, description="Comma-separated source filter, e.g. 'jira,slack'. Omit for all sources."
    ),
    db: Session = Depends(get_db),
) -> SearchOut:
    source_list = [s.strip() for s in sources.split(",")] if sources else None
    return get_search(db, q, source_list)
