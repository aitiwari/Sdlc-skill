# BACKLOG

Project      : Scottish Power Customer Support Dashboard
Last updated : 2026-08-24

Status values: ⬜ NOT STARTED, 🟨 IN PROGRESS, ✅ DONE, ⛔ BLOCKED.

## Tasks

| Task | Story | Phase | Description | Layer | Status | Files touched |
|---|---|---|---|---|---|---|
| TASK-001 | US-001 | 3 | Auth API: POST /auth/login issuing a JWT, password hashing with bcrypt | backend | ✅ | src/backend/app/routers/auth.py, app/services/auth_service.py, app/core/security.py |
| TASK-002 | US-001 | 3 | Auth API: POST /auth/logout / token invalidation on client | backend | ✅ | src/backend/app/routers/auth.py |
| TASK-003 | US-001 | 4 | Login page UI with form validation and error display | frontend | ✅ | src/frontend/src/pages/LoginPage.tsx, context/AuthContext.tsx |
| TASK-004 | US-001 | 4 | Auth context/route guard so dashboard routes require a valid session | frontend | ✅ | src/frontend/src/context/AuthContext.tsx, routes/RequireAuth.tsx |
| TASK-005 | US-001 | 3 | Unit tests for login success, login failure, logout | test | ✅ | src/backend/tests/test_auth.py, src/frontend/tests/LoginPage.test.tsx |
| TASK-006 | US-002 | 3 | Ticket API: GET /tickets returning list with customer + status summary | backend | ✅ | src/backend/app/routers/tickets.py, app/services/ticket_service.py |
| TASK-007 | US-002 | 4 | Dashboard page: ticket table/list component | frontend | ✅ | src/frontend/src/pages/DashboardPage.tsx, components/dashboard/TicketTable.tsx, TicketRow.tsx |
| TASK-008 | US-002 | 4 | Status count summary component | frontend | ✅ | src/frontend/src/components/dashboard/StatusSummary.tsx |
| TASK-009 | US-002 | 3 | Unit tests for ticket list endpoint and empty state | test | ✅ | src/backend/tests/test_tickets.py, src/frontend/tests/StatusSummary.test.tsx |
| TASK-010 | US-003 | 3 | Ticket API: GET /tickets/{id} with customer and notes joined | backend | ✅ | src/backend/app/routers/tickets.py, app/services/ticket_service.py |
| TASK-011 | US-003 | 4 | Ticket detail page UI | frontend | ✅ | src/frontend/src/pages/TicketDetailPage.tsx |
| TASK-012 | US-003 | 3 | Unit tests for detail endpoint incl. not-found case | test | ✅ | src/backend/tests/test_tickets.py |
| TASK-013 | US-004 | 3 | Ticket API: PATCH /tickets/{id}/status with enum validation | backend | ✅ | src/backend/app/routers/tickets.py, app/services/ticket_service.py |
| TASK-014 | US-004 | 4 | Status control (dropdown/buttons) on ticket detail page | frontend | ✅ | src/frontend/src/components/ticket/StatusControl.tsx |
| TASK-015 | US-004 | 3 | Unit tests for valid and invalid status transitions | test | ✅ | src/backend/tests/test_tickets.py |
| TASK-016 | US-005 | 3 | Ticket API: POST /tickets/{id}/notes | backend | ✅ | src/backend/app/routers/notes.py, app/services/ticket_service.py |
| TASK-017 | US-005 | 4 | Note entry form and note history list on ticket detail page | frontend | ✅ | src/frontend/src/components/ticket/NoteForm.tsx, NoteHistory.tsx |
| TASK-018 | US-005 | 3 | Unit tests for note creation incl. empty-body rejection | test | ✅ | src/backend/tests/test_notes.py, src/frontend/tests/NoteForm.test.tsx |
| TASK-019 | US-006 | 3 | Ticket API: GET /tickets?status= query param support | backend | ✅ | src/backend/app/routers/tickets.py, app/services/ticket_service.py |
| TASK-020 | US-006 | 4 | Status filter control on dashboard | frontend | ✅ | src/frontend/src/components/dashboard/TicketFilters.tsx |
| TASK-021 | US-006 | 3 | Unit tests for status filter query | test | ✅ | src/backend/tests/test_tickets.py, src/frontend/tests/TicketFilters.test.tsx |
| TASK-022 | US-007 | 3 | Ticket API: GET /tickets?q= search across customer name and ticket ID | backend | ✅ | src/backend/app/routers/tickets.py, app/services/ticket_service.py |
| TASK-023 | US-007 | 4 | Search input on dashboard | frontend | ✅ | src/frontend/src/components/dashboard/TicketFilters.tsx |
| TASK-024 | US-007 | 3 | Unit tests for search matching and no-match case | test | ✅ | src/backend/tests/test_tickets.py |
| TASK-025 | US-008 | 3 | Ticket API: POST /tickets with validation | backend | ✅ | src/backend/app/routers/tickets.py, app/services/ticket_service.py |
| TASK-026 | US-008 | 4 | New ticket form (customer picker, subject, description, category) | frontend | ✅ | src/frontend/src/pages/NewTicketPage.tsx |
| TASK-027 | US-008 | 3 | Unit tests for creation success and validation failure | test | ✅ | src/backend/tests/test_tickets.py |
| TASK-028 | US-009 | 3 | Category enum validation on create/update ticket endpoints | backend | ✅ | src/backend/app/routers/tickets.py, app/models/enums.py |
| TASK-029 | US-009 | 4 | Category selector on new-ticket form and detail page, category badge on dashboard | frontend | ✅ | src/frontend/src/pages/NewTicketPage.tsx, TicketDetailPage.tsx, components/ticket/CategoryBadge.tsx |
| TASK-030 | US-009 | 3 | Unit tests for category validation | test | ✅ | src/backend/tests/test_tickets.py |
| TASK-031 | US-010 | 3 | Customer API: GET /customers?q= matching account_number or name | backend | ✅ | src/backend/app/routers/customers.py, app/services/customer_service.py |
| TASK-032 | US-010 | 4 | Customer lookup page/panel with search and results list | frontend | ✅ | src/frontend/src/pages/CustomerLookupPage.tsx |
| TASK-033 | US-010 | 3 | Unit tests for customer lookup matching and no-match case | test | ✅ | src/backend/tests/test_customers.py |
| TASK-034 | tech-debt | 5+ | CR-006: extract the duplicated 300ms debounce pattern in DashboardPage, CustomerLookupPage and NewTicketPage into a shared `useDebouncedValue` hook | frontend | ⬜ | |
| TASK-035 | tech-debt | 5+ | CR-007: add rate limiting / lockout on POST /auth/login before any real (non-demo) deployment | backend | ⬜ | |

## Story roll up

| Story | Title | Tasks | Done | Status |
|---|---|---|---|---|
| US-001 | Agent login and logout | 5 | 5 | ✅ |
| US-002 | View ticket dashboard | 4 | 4 | ✅ |
| US-003 | View ticket detail | 3 | 3 | ✅ |
| US-004 | Update ticket status | 3 | 3 | ✅ |
| US-005 | Add note to a ticket | 3 | 3 | ✅ |
| US-006 | Filter tickets by status | 3 | 3 | ✅ |
| US-007 | Search tickets by customer name or ticket ID | 3 | 3 | ✅ |
| US-008 | Create a new ticket | 3 | 3 | ✅ |
| US-009 | Assign ticket category/priority | 3 | 3 | ✅ |
| US-010 | Customer lookup | 3 | 3 | ✅ |
