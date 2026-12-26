# WorkRadar API

FastAPI + SQLAlchemy backend for the WorkRadar MVP demo. Serves sample Jira/GitHub/Slack/email
data for a Payments team of 8 developers. The "AI" briefings, item summaries, and search answers
are deterministic templates generated locally from the sample data (`app/services/ai_service.py`)
— no external API, no key, always available.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
copy .env.example .env
```

The database defaults to a local SQLite file (`workradar.db`), created and seeded automatically
on first run. To use Postgres instead, set `DATABASE_URL` in `.env` to a `postgresql+psycopg2://`
URL and add `psycopg2-binary` to `requirements.txt`.

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

## Endpoints

- `GET /api/dashboard` / `POST /api/dashboard/refresh`
- `GET /api/priority-feed?filter=all|needs_attention|blocked|top_work`
- `GET /api/items/{id}`
- `GET /api/search?q=...&sources=jira,github,slack,email`
- `GET /api/sync-status`
- `POST /api/sync-status/{source}/retry`
- `POST /api/sync-status/{source}/simulate-error` — demo-only helper to show the error state
  (no live integrations to actually fail, so this flips a source to `error` on demand)
- `GET /api/sources/{jira|github|slack|email}` — every sample record for one source, as if just
  fetched from that integration, each with source-specific `details` (Jira: status/priority/
  assignee/labels; GitHub: PR number/branch/reviewers/CI status; Slack: channel/thread replies/
  reactions; email: subject/from/to/cc). Not every record is tied to a work item.
- `GET /api/sources/{source}/{id}` — one record by id

## Notes

- All data is seeded sample data (`app/seed/data.py`) — there are no live Jira/GitHub/Slack/email
  integrations. `EXTRA_SOURCE_RECORDS` adds records that exist in a source but were never turned
  into (or linked to) a work item, so the per-source fetch endpoints return realistic volume.
- AI briefings and item summaries are cached in memory per process; "Refresh" on the dashboard
  forces regeneration (the template output is deterministic, so it'll read the same unless the
  underlying data changed).
