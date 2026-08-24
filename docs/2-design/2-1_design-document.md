# DESIGN DOCUMENT

Project      : Scottish Power Customer Support Dashboard
Document     : Design and Technical Architecture
Phase        : 2
Version      : 0.1
Last updated : 2026-08-24
Status       : Draft

## 1. Overview

A minimal internal ticket-management dashboard for Scottish Power customer
support agents. A FastAPI backend exposes a JSON API over a SQLite database
holding agents, customers, tickets and notes; a React single-page app
provides login, a filterable/searchable ticket dashboard, a ticket detail
view for status updates and notes, ticket creation, and customer lookup.
Auth is JWT-based with a single "Support Agent" role. The build runs
entirely locally in this project (GitHub push only, per ADR-001); no live
hosting is provisioned.

## 2. Chosen tech stack

| Layer | Choice | Why | Alternative rejected |
|---|---|---|---|
| Backend | Python 3.11 + FastAPI + SQLModel | Fast to ship, typed, automatic OpenAPI docs, matches pipeline defaults | .NET 8 Minimal API + EF Core — no .NET estate or requirement |
| Frontend | React 18 + Vite + TypeScript + Tailwind CSS | Fast to ship, minimal boilerplate, strong typing | Angular 17 + Angular Material — no existing Angular estate |
| Database | SQLite (file, local) | Zero-config, sufficient for a single-instance demo build | Postgres (Neon/Supabase) — only needed for multi-writer or live deployment, deferred |
| LLM | Not used | Product has no AI/LLM requirement | — |
| Hosting | Not deployed in this build (per ADR-001) | User chose GitHub push only | Vercel + Render documented as future path |
| CI | None added in this build | Not required for GitHub-push-only delivery; local test commands cover validation | GitHub Actions deferred |

Recorded as ADR-002 in `docs/DECISIONS.md`.

## 3. System context

![Context](diagrams/context.png)

A single actor (Support Agent) uses the dashboard through a browser. The
system reads and writes a local SQLite database. No external systems are
integrated.

## 4. Component architecture

![Architecture](diagrams/architecture.png)

| Component | Responsibility | Talks to |
|---|---|---|
| React pages (Login, Dashboard, TicketDetail, NewTicket, CustomerLookup) | Render UI, hold local view state | API client |
| API client | Attach JWT bearer header, call backend, handle errors | FastAPI routers |
| API routers (auth, tickets, notes, customers) | Validate request shape, enforce auth, delegate to services | Service layer |
| Service layer (auth_service, ticket_service, customer_service) | Business rules: password check, status enum, category enum, search matching | Repository layer |
| Repository layer | SQLModel session queries, no business logic | SQLModel models / SQLite |
| SQLModel models | Define Agent, Customer, Ticket, Note schema and relationships | SQLite file |

## 5. Data model

![Data model](diagrams/data-model.png)

| Entity | Field | Type | Constraint |
|---|---|---|---|
| Agent | id | int | PK, autoincrement |
| Agent | name | str | not null |
| Agent | email | str | unique, not null |
| Agent | password_hash | str | not null, bcrypt |
| Agent | created_at | datetime | not null, default now |
| Customer | id | int | PK, autoincrement |
| Customer | name | str | not null |
| Customer | account_number | str | unique, not null |
| Customer | email | str | nullable |
| Customer | phone | str | nullable |
| Ticket | id | int | PK, autoincrement |
| Ticket | customer_id | int | FK -> Customer.id, not null |
| Ticket | assigned_agent_id | int | FK -> Agent.id, nullable |
| Ticket | subject | str | not null |
| Ticket | description | str | not null |
| Ticket | category | enum | billing \| outage \| meter \| general, not null |
| Ticket | status | enum | open \| in_progress \| resolved, not null, default open |
| Ticket | created_at | datetime | not null, default now |
| Ticket | updated_at | datetime | not null, updated on write |
| Note | id | int | PK, autoincrement |
| Note | ticket_id | int | FK -> Ticket.id, not null |
| Note | agent_id | int | FK -> Agent.id, not null |
| Note | body | str | not null, min length 1 |
| Note | created_at | datetime | not null, default now |

## 6. API design

Base path: `/api/v1`

| Method | Path | Purpose | Request | Response | Codes |
|---|---|---|---|---|---|
| GET | /health | Liveness check | — | `{ "status": "ok" }` | 200 |
| POST | /auth/login | Authenticate agent, issue JWT | `{ email, password }` | `{ access_token, token_type, agent: {id, name, email} }` | 200, 401 |
| POST | /auth/logout | Client-side session end (stateless JWT; endpoint documents intent, no server state) | — (Bearer) | `{ "status": "ok" }` | 200 |
| GET | /tickets | List tickets, optional filter/search | query: `status?`, `q?` | `{ items: [Ticket], counts: {open, in_progress, resolved} }` | 200, 401 |
| POST | /tickets | Create a ticket | `{ customer_id, subject, description, category }` | `Ticket` (status=open) | 201, 400, 401, 404 |
| GET | /tickets/{id} | Ticket detail incl. customer + notes | — | `TicketDetail { ticket, customer, notes: [Note] }` | 200, 401, 404 |
| PATCH | /tickets/{id}/status | Update ticket status | `{ status }` | `Ticket` | 200, 400, 401, 404 |
| PATCH | /tickets/{id}/category | Update ticket category | `{ category }` | `Ticket` | 200, 400, 401, 404 |
| POST | /tickets/{id}/notes | Add a note to a ticket | `{ body }` | `Note` | 201, 400, 401, 404 |
| GET | /customers | Look up customers | query: `q` (name or account_number) | `{ items: [Customer] }` | 200, 401 |

All routes except `/health` and `/auth/login` require `Authorization: Bearer <JWT>`; a missing or invalid token returns 401.

## 7. Key flow

![Sequence](diagrams/sequence-main-flow.png)

Login, load dashboard, open a ticket, update status and add a note — the
Slice 1 end-to-end path.

## 8. Frontend design

**Route map**

| Route | Screen | Auth required |
|---|---|---|
| `/login` | Login | No |
| `/` (redirects to `/dashboard`) | — | Yes |
| `/dashboard` | Ticket dashboard: list, filter, search, status counts | Yes |
| `/tickets/new` | New ticket form | Yes |
| `/tickets/:id` | Ticket detail: info, status control, notes | Yes |
| `/customers` | Customer lookup | Yes |

**State approach**: React Context for the auth token and current agent
(persisted to `localStorage`). Per-screen local state (React `useState`) for
list/filter/search/form data — no global state library needed at this
scale. API calls go through one typed `apiClient` module.

**Component hierarchy — Dashboard (main screen)**

```
DashboardPage
├── StatusSummary (open / in_progress / resolved counts)
├── TicketFilters (status dropdown, search input)
├── TicketTable
│   └── TicketRow (per ticket: customer, status badge, category badge, updated time, link to detail)
└── NewTicketButton (links to /tickets/new)
```

## 9. Non functional design

- **Performance**: list/search/detail endpoints target < 500 ms against the
  seeded demo dataset (≤ 200 tickets); no pagination needed at this volume,
  but the list endpoint accepts `status`/`q` filters to keep payloads small.
- **Logging**: structured logs (JSON) from FastAPI request middleware,
  including method, path, status code and duration.
- **Error handling**: FastAPI exception handlers return a consistent
  `{ "detail": "..." }` JSON error shape; frontend surfaces `detail` in
  inline form/page error states.
- **Configuration**: backend reads `DATABASE_URL`, `JWT_SECRET`,
  `JWT_EXPIRES_MINUTES` from environment (`.env`, gitignored); frontend
  reads `VITE_API_BASE_URL`.
- **Caching**: none required at this scale.

## 10. Security design

- **Auth**: JWT bearer tokens, HS256, short expiry (default 8 hours),
  issued on `/auth/login`. Passwords hashed with bcrypt (NFR-002); never
  logged or returned by the API.
- **Input validation**: Pydantic/SQLModel schemas validate every request
  body; `status` and `category` are enums rejecting unknown values
  (REQ-007, REQ-010).
- **Transport**: HTTPS assumed in any deployed environment; CORS restricted
  to the known frontend origin (never `*`) once an origin is configured.
- **Secrets**: `.env.example` only in the repo; real secrets stay local/out
  of version control.
- **Data at rest**: SQLite file is local to the backend process; not
  exposed directly to the frontend.

## 11. Deployment view

![Deployment](diagrams/deployment.png)

**This build**: local development only. Backend runs with
`uvicorn app.main:app --reload` on `:8000`; frontend runs with
`npm run dev` (Vite) on `:5173`, proxying `/api` to the backend. SQLite file
`app.db` is created and seeded on backend startup.

**Future path (not run in this build, phase 10 skipped per ADR-001)**:
frontend to Vercel as a static build, backend to Render/Fly.io as a
container, database migrated to Postgres (Neon free tier). Rollback would
be a redeploy of the previous Vercel/Render build.

## 12. Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| SQLite is single-writer; would not scale past a demo | Low (out of scope for this build) | Medium if deployed multi-user | Documented upgrade path to Postgres via SQLModel/SQLAlchemy dialect swap |
| No CI means regressions only caught locally | Medium | Low for a single-contributor demo build | Local pytest/Vitest/Playwright runs are part of each later phase's quality gate |
| Single agent role means no separation of duties | Low (explicit scope decision) | Low | Documented as out of scope in `1-3_scope-and-slices.md`, easy to extend later |

## 13. Traceability

| REQ | Story | Component | API | Screen |
|---|---|---|---|---|
| REQ-001 | US-001 | auth_service | POST /auth/login | Login |
| REQ-011 | US-001 | auth_service | POST /auth/logout | Login/Dashboard (logout control) |
| REQ-002 | US-002 | ticket_service | GET /tickets | Dashboard |
| REQ-012 | US-002 | ticket_service | GET /tickets (counts) | Dashboard (StatusSummary) |
| REQ-003 | US-006 | ticket_service | GET /tickets?status= | Dashboard (TicketFilters) |
| REQ-004 | US-007 | ticket_service | GET /tickets?q= | Dashboard (TicketFilters) |
| REQ-005 | US-003 | ticket_service | GET /tickets/{id} | TicketDetail |
| REQ-006 | US-008 | ticket_service | POST /tickets | NewTicket |
| REQ-007 | US-004 | ticket_service | PATCH /tickets/{id}/status | TicketDetail |
| REQ-010 | US-009 | ticket_service | PATCH /tickets/{id}/category, POST /tickets | NewTicket, TicketDetail |
| REQ-008 | US-005 | ticket_service | POST /tickets/{id}/notes | TicketDetail |
| REQ-009 | US-010 | customer_service | GET /customers | CustomerLookup |
