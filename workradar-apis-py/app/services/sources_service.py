from sqlalchemy.orm import Session

from app.models.enums import Source
from app.models.evidence import Evidence
from app.schemas.evidence import EvidenceOut
from app.services.common import evidence_out


class SourceRecordNotFoundError(Exception):
    pass


def get_source_records(db: Session, source: str) -> list[EvidenceOut]:
    rows = (
        db.query(Evidence)
        .filter(Evidence.source == Source(source))
        .order_by(Evidence.occurred_at.desc())
        .all()
    )
    return [evidence_out(row) for row in rows]


def get_source_record(db: Session, source: str, record_id: int) -> EvidenceOut:
    row = (
        db.query(Evidence)
        .filter(Evidence.source == Source(source), Evidence.id == record_id)
        .one_or_none()
    )
    if row is None:
        raise SourceRecordNotFoundError(f"No {source} record with id {record_id}")
    return evidence_out(row)
