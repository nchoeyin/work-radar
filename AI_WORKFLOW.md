# AI Workflow — WorkRadar MVP

## AI tools used

- **Claude Code (Sonnet 5)** — the only AI tool used. It drove the full build end-to-end: reading
  the PRD and UX spec, scaffolding both services, writing all backend and frontend code, running
  installs/builds, and debugging failures.
- No other AI/LLM service was used at runtime. The app's "AI" panels (daily briefing, item
  summary, search answer) are deterministic Python templates written by Claude Code, not calls to
  an external model — see trade-offs below.

## Significant prompts

1. **Initial build prompt** — pasted the full WorkRadar PRD and UX design doc verbatim, then:
   *"implement this with folder as workradar-ui as ui and workradar-apis-py as backend. Use
   angular with tailwind css as frontend and fastapi with pydantic and alchemy as db."*
2. **Scope clarification** (asked by Claude Code before writing code): how to generate the "AI"
   content (real Claude API vs. templates), which database to use (Postgres via Docker vs.
   SQLite), and how literally to follow the UX doc's "prototype limits" for Refresh/Retry/Search/
   item actions.
3. *"I don't want my anthropic key."* then *"use some dummy apis available."* — redirected the AI
   content strategy away from a live LLM call entirely, landing on local deterministic templates.
4. *"open it in the browser and check it out"* — surfaced that no browser-automation tool was
   connected this session, so visual verification had to be deferred to the user.

## What AI generated

- The entire backend (`workradar-apis-py`): SQLAlchemy models, Pydantic schemas, FastAPI routers,
  sample seed data for an 8-person Payments team, and the deterministic AI-text templates.
- The entire frontend (`workradar-ui`): Angular 19 standalone app, Tailwind v4 theme matching the
  spec's colors/type, all four screens (Dashboard, Priority Feed, Item Details, Search) plus
  empty/error states, shared components, and routing.
- Project scaffolding, `.env`/`.gitignore` files, and READMEs for both services.
- End-to-end verification via `curl` against both APIs, `npm install`/`ng build`, and manual CORS
  checks — no visual/browser check was possible this session.

## What I modified

- Chose SQLite over Postgres-in-Docker once Claude Code found Docker wasn't installed on the
  machine (two native Postgres services existed instead, but credentials were unknown).
- Declined to supply a personal Anthropic API key, then chose local deterministic templates over
  a public placeholder-text API for the "AI" panels, once it was clear no free keyless LLM could
  produce grounded output.
- Approved making Refresh/Retry/Search call real endpoints while keeping Snooze/Not relevant/Mark
  resolved visual-only, matching the PRD's must-have vs. nice-to-have split.
- Directed Claude Code to pin a suspicious transitive npm dependency (`magic-string`) to its last
  known-good release rather than silently work around the build error it caused.

## Key trade-offs

- **Deterministic templates vs. a live LLM**: traded away genuinely generative/varied language for
  zero cost, no key management, and 100% uptime — consistent with the PRD's "be honest about
  data" principle, though it diverges from the PRD's literal "real AI summaries" requirement.
- **SQLite vs. Postgres**: traded production fidelity for a zero-setup local demo; the swap to
  Postgres is documented as a one-line connection-string change for later.
- **Narrow interactivity scope**: Refresh/Retry/Search are real; Snooze/Not relevant/Mark resolved
  are intentionally not persisted, avoiding backend surface area for actions outside the MVP's
  must-have scope.
- **Security vigilance over speed**: paused mid-build to flag a possible npm supply-chain issue
  (an unexplained repository-ownership change on a widely-used package) rather than quietly
  installing around it, costing some turnaround time in exchange for not trusting an unverified
  package change.
