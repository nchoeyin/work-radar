from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.enums import Source
from app.models.evidence import Evidence
from app.schemas.search import SearchCountsOut, SearchOut, SearchResultOut
from app.services import ai_service
from app.services.common import person_out

_SNIPPET_LENGTH = 220


def _snippet(text: str) -> str:
    return text if len(text) <= _SNIPPET_LENGTH else text[: _SNIPPET_LENGTH - 1].rstrip() + "…"


def get_search(db: Session, query: str, sources: list[str] | None) -> SearchOut:
    query = query.strip()
    if not query:
        return SearchOut(
            query=query,
            answer=None,
            answer_available=False,
            answer_error_message=None,
            counts=SearchCountsOut(all=0, jira=0, github=0, slack=0, email=0),
            results=[],
        )

    like = f"%{query}%"
    all_matches = (
        db.query(Evidence)
        .filter(or_(Evidence.title.ilike(like), Evidence.excerpt.ilike(like)))
        .order_by(Evidence.occurred_at.desc())
        .all()
    )

    counts = SearchCountsOut(
        all=len(all_matches),
        jira=sum(1 for e in all_matches if e.source == Source.jira),
        github=sum(1 for e in all_matches if e.source == Source.github),
        slack=sum(1 for e in all_matches if e.source == Source.slack),
        email=sum(1 for e in all_matches if e.source == Source.email),
    )

    filtered = [e for e in all_matches if not sources or e.source.value in sources]

    results = [
        SearchResultOut(
            id=e.id,
            source=e.source.value,
            title=e.title,
            author=person_out(e.author),
            occurred_at=e.occurred_at,
            url=e.url,
            snippet=_snippet(e.excerpt),
            work_item_id=e.work_item_id,
        )
        for e in filtered
    ]

    if not filtered:
        return SearchOut(
            query=query,
            answer=f'No matching records found for "{query}".',
            answer_available=True,
            answer_error_message=None,
            counts=counts,
            results=[],
        )

    try:
        answer = ai_service.generate_search_answer(query, filtered[:8])
        return SearchOut(
            query=query,
            answer=answer,
            answer_available=True,
            answer_error_message=None,
            counts=counts,
            results=results,
        )
    except ai_service.AiUnavailableError as exc:
        return SearchOut(
            query=query,
            answer=None,
            answer_available=False,
            answer_error_message=exc.message,
            counts=counts,
            results=results,
        )
