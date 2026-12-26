from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.evidence import EvidenceOut
from app.services.sources_service import SourceRecordNotFoundError, get_source_record, get_source_records

router = APIRouter(prefix="/api/sources", tags=["sources"])

SourceValue = Literal["jira", "github", "slack", "email"]


@router.get(
    "/{source}",
    response_model=list[EvidenceOut],
    summary="Fetch all sample records for a source",
    description="Raw sample records for one source, as if freshly fetched from that "
    "integration. Each record's `details` field is typed per source (Jira: status/priority/"
    "assignee/labels; GitHub: PR number/branch/reviewers/CI status; Slack: channel/thread "
    "replies/reactions; email: subject/from/to/cc). Not every record is linked to a work item.",
)
def read_source_records(
    source: SourceValue = Path(description="One of jira, github, slack, email."),
    db: Session = Depends(get_db),
) -> list[EvidenceOut]:
    return get_source_records(db, source)


@router.get(
    "/{source}/{record_id}",
    response_model=EvidenceOut,
    summary="Fetch one source record",
    responses={404: {"description": "No record with that id for that source."}},
)
def read_source_record(
    source: SourceValue = Path(description="One of jira, github, slack, email."),
    record_id: int = Path(description="The record's numeric id."),
    db: Session = Depends(get_db),
) -> EvidenceOut:
    try:
        return get_source_record(db, source, record_id)
    except SourceRecordNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
