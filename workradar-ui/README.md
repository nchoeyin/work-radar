# WorkRadar UI

Angular 19 (standalone components) + Tailwind CSS v4 frontend for the WorkRadar MVP demo.

## Setup

```bash
npm install
```

The backend API is expected at `http://localhost:8000/api` (see `src/app/core/config.ts`). Start
`workradar-apis-py` first.

## Run

```bash
npm start
```

Open http://localhost:4200.

## Pages

- `/dashboard` — daily briefing, summary tiles, needs attention, top work, blocked, activity
- `/priority-feed` — filterable ranked list of all flagged/planned items
- `/items/:id` — item detail with AI summary, evidence, side panel
- `/search` — cross-source search with an AI answer

## Notes

- Refresh (dashboard) and Retry (sync error banner / sidebar) call the real backend.
- Snooze / Not relevant / Mark resolved on the item page are visual-only — they are not persisted,
  matching the PRD's "nice-to-have" scope for those actions.
- `magic-string` is pinned via `overrides` in `package.json` to `0.30.21` — newer 1.x releases
  dropped CommonJS support (breaking the Angular build) and, as of 1.5.1, started pointing to an
  unfamiliar GitHub repo instead of the original maintainer's. Don't remove this override without
  re-checking upstream.
