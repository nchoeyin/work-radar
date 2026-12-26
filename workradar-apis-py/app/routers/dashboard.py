from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.dashboard import DashboardOut
from app.services.dashboard_service import get_dashboard

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get(
    "",
    response_model=DashboardOut,
    summary="Get today's dashboard",
    description="Returns the AI daily briefing, summary tiles, needs-attention/top-work/blocked "
    "lists, today's activity timeline, and sync status for all four sources. The AI briefing is "
    "cached — this does not regenerate it.",
)
def read_dashboard(db: Session = Depends(get_db)) -> DashboardOut:
    return get_dashboard(db, force_refresh=False)


@router.post(
    "/refresh",
    response_model=DashboardOut,
    summary="Refresh the dashboard",
    description="Recomputes the dashboard and forces regeneration of the AI daily briefing, "
    "then returns the same shape as GET /api/dashboard.",
)
def refresh_dashboard(db: Session = Depends(get_db)) -> DashboardOut:
    return get_dashboard(db, force_refresh=True)
