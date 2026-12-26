from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import Base, SessionLocal, engine
from app.routers import dashboard, items, priority_feed, search, sources, sync_status
from app.seed.seed import seed_if_empty

settings = get_settings()

TAGS_METADATA = [
    {
        "name": "dashboard",
        "description": "The daily briefing, summary tiles, needs-attention/top-work/blocked "
        "lists and today's activity timeline — everything on the Dashboard screen.",
    },
    {
        "name": "priority-feed",
        "description": "Every flagged and planned work item in ranked order, filterable by "
        "all / needs attention / blocked / top work.",
    },
    {
        "name": "items",
        "description": "Single work item detail: AI summary, evidence, and side-panel metadata.",
    },
    {
        "name": "search",
        "description": "Cross-source search over Jira, GitHub, Slack and email sample data, "
        "with a short AI-generated answer.",
    },
    {
        "name": "sources",
        "description": "Raw per-source sample records (Jira/GitHub/Slack/email), as if freshly "
        "fetched from each integration. Not all records are linked to a work item.",
    },
    {
        "name": "sync-status",
        "description": "Per-source sync health (ok/error), used for the sidebar indicators and "
        "the dashboard's error banner. Includes a demo-only endpoint to simulate a failed sync.",
    },
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_if_empty(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="WorkRadar API",
    version="0.1.0",
    description=(
        "Backend for the WorkRadar MVP demo — one AI-summarised, source-linked view of a "
        "team's work across Jira, GitHub, Slack and email. All data is seeded sample data for a "
        "Payments team of 8 developers; there are no live integrations."
    ),
    openapi_tags=TAGS_METADATA,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard.router)
app.include_router(priority_feed.router)
app.include_router(items.router)
app.include_router(search.router)
app.include_router(sources.router)
app.include_router(sync_status.router)


@app.get("/api/health", tags=["health"], summary="Liveness check")
def health() -> dict:
    return {"status": "ok"}
