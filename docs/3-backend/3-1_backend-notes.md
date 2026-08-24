# Backend notes

Project      : Scottish Power Customer Support Dashboard
Document     : Backend implementation notes
Phase        : 3
Version      : 0.1
Last updated : 2026-08-24
Status       : Draft

## How to run

```bash
cd src/backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # edit JWT_SECRET for anything beyond local dev
uvicorn app.main:app --reload --port 8000
```

- Health check: `GET http://localhost:8000/api/v1/health` → `{"status": "ok"}`
- Interactive API docs: `http://localhost:8000/docs` (FastAPI auto OpenAPI)
- A SQLite file `app.db` is created next to `app/` on first run and seeded
  automatically with 2 demo agents, 4 demo customers and 5 demo tickets
  (with notes) — see `app/db/seed.py`. Seeding is skipped if any agent
  already exists, so it only runs once per database.

**Demo login** (for phase 4 frontend development and the phase-end demo):

| Email | Password |
|---|---|
| fiona.ross@scottishpower.example | agent1234 |
| callum.bell@scottishpower.example | agent1234 |

## Run the tests

```bash
cd src/backend && source .venv/bin/activate && pytest -q
```

Result at time of writing: **26 passed**, 0 failed. Tests use an isolated
in-memory SQLite database per test (see `tests/conftest.py`) — they never
touch the real `app.db` file.

## Endpoint list as built

Base path: `/api/v1`. All routes except `/health` and `/auth/login` require
`Authorization: Bearer <token>`.

| Method | Path | Status |
|---|---|---|
| GET | /health | Built |
| POST | /auth/login | Built |
| POST | /auth/logout | Built |
| GET | /tickets (query: `status_filter`, `q`) | Built |
| POST | /tickets | Built |
| GET | /tickets/{id} | Built |
| PATCH | /tickets/{id}/status | Built |
| PATCH | /tickets/{id}/category | Built |
| POST | /tickets/{id}/notes | Built |
| GET | /customers (query: `q`) | Built |

## Sample responses

`POST /auth/login`
```json
{
  "access_token": "eyJhbGciOi...",
  "token_type": "bearer",
  "agent": { "id": 1, "name": "Fiona Ross", "email": "fiona.ross@scottishpower.example" }
}
```

`GET /tickets` (truncated)
```json
{
  "items": [
    {
      "id": 5, "customer_id": 1, "customer_name": "Margaret Wallace",
      "subject": "Meter reading dispute", "category": "meter", "status": "in_progress",
      "created_at": "2026-08-24T16:29:15Z", "updated_at": "2026-08-24T16:29:15Z"
    }
  ],
  "counts": { "open": 2, "in_progress": 2, "resolved": 1 }
}
```

`GET /tickets/{id}` returns `{ ticket, customer, notes: [...] }`.

## Deviations from the design, with reason

1. **Password hashing uses the `bcrypt` package directly, not `passlib`.**
   The design document specified "bcrypt via passlib or equivalent" in
   spirit (NFR-002: bcrypt or argon2). `passlib`'s bcrypt backend is
   incompatible with `bcrypt>=4.1` in this environment (a known upstream
   issue: `AttributeError: module 'bcrypt' has no attribute '__about__'`,
   then a `ValueError` on the 72-byte input check). Calling `bcrypt.hashpw`
   / `bcrypt.checkpw` directly avoids the incompatibility entirely while
   still meeting NFR-002 (bcrypt hashing, never plaintext). No API or
   schema change resulted from this.
2. **Query parameter is named `status_filter`, not `status`.** `status` is
   also a field name inside the response body's `Ticket` objects; FastAPI's
   query-parameter binding works cleanly either way, but `status_filter`
   avoids any ambiguity for frontend developers reading the OpenAPI schema.
   Documented here since the phase 2 design table used `status` informally.
3. **Ticket status counts in `GET /tickets` always reflect the full ticket
   set**, not the currently applied filter/search — this matches REQ-012's
   intent (an always-accurate dashboard summary) rather than recomputing
   counts from a filtered subset, which would be misleading.

## What's deferred

- Frontend (phase 4) will consume this API.
- Integration tests exercising the full Slice 1 flow end-to-end, and the
  Playwright e2e suite, are added in phase 6 per the pipeline's phase
  split (unit tests are written alongside the code they cover, per
  `developer-guidelines.md`'s definition of done).
- CI (GitHub Actions) was deliberately not added in this build — see
  ADR-002.
