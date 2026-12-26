from typing import Literal

from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.sync_status import SyncStatusOut
from app.services.sync_service import get_sync_statuses, retry_sync, simulate_sync_error

router = APIRouter(prefix="/api/sync-status", tags=["sync-status"])

SourceValue = Literal["jira", "github", "slack", "email"]


@router.get(
    "",
    response_model=list[SyncStatusOut],
    summary="Get sync status for all sources",
)
def read_sync_statuses(db: Session = Depends(get_db)) -> list[SyncStatusOut]:
    return get_sync_statuses(db)


@router.post(
    "/{source}/retry",
    response_model=SyncStatusOut,
    summary="Retry a failed sync",
    description="Marks the source as synced again (status=ok, last_synced_at=now). There is no "
    "live integration to actually retry, so this always succeeds.",
)
def retry_source(
    source: SourceValue = Path(description="One of jira, github, slack, email."),
    db: Session = Depends(get_db),
) -> SyncStatusOut:
    return retry_sync(db, source)


@router.post(
    "/{source}/simulate-error",
    response_model=list[SyncStatusOut],
    summary="Simulate a sync failure (demo only)",
    description="Flips one source to status=error so the dashboard's error banner and sidebar "
    "indicator can be demoed without a live integration to actually fail.",
)
def simulate_error(
    source: SourceValue = Path(description="One of jira, github, slack, email."),
    db: Session = Depends(get_db),
) -> list[SyncStatusOut]:
    simulate_sync_error(db, source, f"Could not reach {source.title()}. Last sync failed.")
    return get_sync_statuses(db)
