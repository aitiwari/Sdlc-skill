# Folder structure

Project      : Scottish Power Customer Support Dashboard
Document     : Folder structure for phases 3-4
Phase        : 2
Version      : 0.1
Last updated : 2026-08-24

This is the exact layout phase 3 (backend) and phase 4 (frontend) create, so
coding starts without guesswork.

```
src/backend/
  .venv/                          # local virtualenv, created in phase 3, gitignored
  app/
    __init__.py
    main.py                       # FastAPI app, CORS, router registration, startup seed
    config.py                     # env-based settings (DATABASE_URL, JWT_SECRET, ...)
    db.py                         # SQLModel engine/session setup
    deps.py                       # get_current_agent dependency (JWT decode)
    models/
      __init__.py
      agent.py                    # Agent SQLModel
      customer.py                 # Customer SQLModel
      ticket.py                   # Ticket SQLModel, Status/Category enums
      note.py                     # Note SQLModel
    schemas/
      __init__.py
      auth.py                     # LoginRequest, TokenResponse
      ticket.py                   # TicketCreate, TicketOut, TicketDetailOut, StatusUpdate, CategoryUpdate
      customer.py                 # CustomerOut
      note.py                     # NoteCreate, NoteOut
    routers/
      __init__.py
      auth.py                     # POST /auth/login, POST /auth/logout
      tickets.py                  # GET/POST /tickets, GET/PATCH /tickets/{id}...
      notes.py                    # POST /tickets/{id}/notes
      customers.py                # GET /customers
      health.py                   # GET /health
    services/
      __init__.py
      auth_service.py             # password verify, JWT issue
      ticket_service.py           # list/filter/search, create, status/category update
      customer_service.py         # lookup by account_number or name
    repositories/
      __init__.py
      ticket_repo.py
      customer_repo.py
      agent_repo.py
      note_repo.py
    seed.py                       # seeds demo agents, customers, tickets, notes on first run
  tests/
    __init__.py
    conftest.py                   # test client + in-memory/temp SQLite fixture
    test_auth.py
    test_tickets.py
    test_notes.py
    test_customers.py
  pyproject.toml (or requirements.txt)
  .env.example                    # backend-specific example (JWT_SECRET, DATABASE_URL)

src/frontend/
  index.html
  vite.config.ts
  tsconfig.json
  tailwind.config.js
  postcss.config.js
  package.json
  .env.example                    # VITE_API_BASE_URL
  src/
    main.tsx
    App.tsx                       # router setup
    api/
      client.ts                   # fetch wrapper, attaches Bearer token
      auth.ts
      tickets.ts
      customers.ts
    context/
      AuthContext.tsx             # login/logout, current agent, token persistence
    routes/
      RequireAuth.tsx             # route guard
    pages/
      LoginPage.tsx
      DashboardPage.tsx
      TicketDetailPage.tsx
      NewTicketPage.tsx
      CustomerLookupPage.tsx
    components/
      dashboard/
        StatusSummary.tsx
        TicketFilters.tsx
        TicketTable.tsx
        TicketRow.tsx
      ticket/
        StatusControl.tsx
        NoteForm.tsx
        NoteHistory.tsx
        CategoryBadge.tsx
      common/
        Button.tsx
        Input.tsx
        Select.tsx
        EmptyState.tsx
        ErrorBanner.tsx
    types/
      index.ts                    # Ticket, Customer, Note, Agent TS types
    styles/
      index.css                   # Tailwind entry, Scottish Power placeholder theme tokens
  tests/
    StatusSummary.test.tsx
    TicketFilters.test.tsx
    NoteForm.test.tsx

tests/e2e/
  auth.spec.ts                    # login success/failure, logout
  ticket-dashboard.spec.ts        # dashboard load, filter, search
  ticket-workflow.spec.ts         # open ticket -> change status -> add note (Slice 1 flow)
  customer-lookup.spec.ts         # lookup by account number and name
  playwright.config.ts
```

## Notes

- Layering follows `agent/shared/developer-guidelines.md`: routers stay
  thin, business rules live in `services/`, database access is isolated in
  `repositories/`.
- `app/seed.py` runs on backend startup in development so the dashboard has
  data to show immediately (no manual seeding step needed for the demo).
- Theme tokens (Tailwind config) use a Scottish-Power-inspired placeholder
  palette (deep purple/indigo primary, warm amber accent) — explicitly not
  the real trademarked brand assets, as noted in the root `README.md`.
