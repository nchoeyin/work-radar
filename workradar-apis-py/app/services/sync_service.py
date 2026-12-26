from datetime import datetime

from sqlalchemy.orm import Session

from app.models.enums import Source, SyncState
from app.models.sync_status import SyncStatus
from app.schemas.sync_status import SyncStatusOut


def get_sync_statuses(db: Session) -> list[SyncStatusOut]:
    rows = db.query(SyncStatus).order_by(SyncStatus.source.asc()).all()
    return [
        SyncStatusOut(
            source=row.source.value,
            status=row.status.value,
            last_synced_at=row.last_synced_at,
            age_minutes=max(0, int((datetime.utcnow() - row.last_synced_at).total_seconds() / 60)),
            error_message=row.error_message,
        )
        for row in rows
    ]


def simulate_sync_error(db: Session, source: str, message: str) -> None:
    row = db.query(SyncStatus).filter(SyncStatus.source == Source(source)).one()
    row.status = SyncState.error
    row.error_message = message
    db.commit()


def retry_sync(db: Session, source: str) -> SyncStatusOut:
    row = db.query(SyncStatus).filter(SyncStatus.source == Source(source)).one()
    row.status = SyncState.ok
    row.error_message = None
    row.last_synced_at = datetime.utcnow()
    db.commit()
    db.refresh(row)
    return SyncStatusOut(
        source=row.source.value,
        status=row.status.value,
        last_synced_at=row.last_synced_at,
        age_minutes=0,
        error_message=row.error_message,
    )
