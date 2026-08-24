# BACKLOG

Project      : Scottish Power Customer Support Dashboard
Last updated : 2026-08-24

Status values: ⬜ NOT STARTED, 🟨 IN PROGRESS, ✅ DONE, ⛔ BLOCKED.

## Tasks

| Task | Story | Phase | Description | Layer | Status | Files touched |
|---|---|---|---|---|---|---|
| TASK-001 | US-001 | 3 | Auth API: POST /auth/login issuing a JWT, password hashing with bcrypt | backend | ⬜ | |
| TASK-002 | US-001 | 3 | Auth API: POST /auth/logout / token invalidation on client | backend | ⬜ | |
| TASK-003 | US-001 | 4 | Login page UI with form validation and error display | frontend | ⬜ | |
| TASK-004 | US-001 | 4 | Auth context/route guard so dashboard routes require a valid session | frontend | ⬜ | |
| TASK-005 | US-001 | 6 | Unit tests for login success, login failure, logout | test | ⬜ | |
| TASK-006 | US-002 | 3 | Ticket API: GET /tickets returning list with customer + status summary | backend | ⬜ | |
| TASK-007 | US-002 | 4 | Dashboard page: ticket table/list component | frontend | ⬜ | |
| TASK-008 | US-002 | 4 | Status count summary component | frontend | ⬜ | |
| TASK-009 | US-002 | 6 | Unit tests for ticket list endpoint and empty state | test | ⬜ | |
| TASK-010 | US-003 | 3 | Ticket API: GET /tickets/{id} with customer and notes joined | backend | ⬜ | |
| TASK-011 | US-003 | 4 | Ticket detail page UI | frontend | ⬜ | |
| TASK-012 | US-003 | 6 | Unit tests for detail endpoint incl. not-found case | test | ⬜ | |
| TASK-013 | US-004 | 3 | Ticket API: PATCH /tickets/{id}/status with enum validation | backend | ⬜ | |
| TASK-014 | US-004 | 4 | Status control (dropdown/buttons) on ticket detail page | frontend | ⬜ | |
| TASK-015 | US-004 | 6 | Unit tests for valid and invalid status transitions | test | ⬜ | |
| TASK-016 | US-005 | 3 | Ticket API: POST /tickets/{id}/notes | backend | ⬜ | |
| TASK-017 | US-005 | 4 | Note entry form and note history list on ticket detail page | frontend | ⬜ | |
| TASK-018 | US-005 | 6 | Unit tests for note creation incl. empty-body rejection | test | ⬜ | |
| TASK-019 | US-006 | 3 | Ticket API: GET /tickets?status= query param support | backend | ⬜ | |
| TASK-020 | US-006 | 4 | Status filter control on dashboard | frontend | ⬜ | |
| TASK-021 | US-006 | 6 | Unit tests for status filter query | test | ⬜ | |
| TASK-022 | US-007 | 3 | Ticket API: GET /tickets?q= search across customer name and ticket ID | backend | ⬜ | |
| TASK-023 | US-007 | 4 | Search input on dashboard | frontend | ⬜ | |
| TASK-024 | US-007 | 6 | Unit tests for search matching and no-match case | test | ⬜ | |
| TASK-025 | US-008 | 3 | Ticket API: POST /tickets with validation | backend | ⬜ | |
| TASK-026 | US-008 | 4 | New ticket form (customer picker, subject, description, category) | frontend | ⬜ | |
| TASK-027 | US-008 | 6 | Unit tests for creation success and validation failure | test | ⬜ | |
| TASK-028 | US-009 | 3 | Category enum validation on create/update ticket endpoints | backend | ⬜ | |
| TASK-029 | US-009 | 4 | Category selector on new-ticket form and detail page, category badge on dashboard | frontend | ⬜ | |
| TASK-030 | US-009 | 6 | Unit tests for category validation | test | ⬜ | |
| TASK-031 | US-010 | 3 | Customer API: GET /customers?q= matching account_number or name | backend | ⬜ | |
| TASK-032 | US-010 | 4 | Customer lookup page/panel with search and results list | frontend | ⬜ | |
| TASK-033 | US-010 | 6 | Unit tests for customer lookup matching and no-match case | test | ⬜ | |

## Story roll up

| Story | Title | Tasks | Done | Status |
|---|---|---|---|---|
| US-001 | Agent login and logout | 5 | 0 | ⬜ |
| US-002 | View ticket dashboard | 4 | 0 | ⬜ |
| US-003 | View ticket detail | 3 | 0 | ⬜ |
| US-004 | Update ticket status | 3 | 0 | ⬜ |
| US-005 | Add note to a ticket | 3 | 0 | ⬜ |
| US-006 | Filter tickets by status | 3 | 0 | ⬜ |
| US-007 | Search tickets by customer name or ticket ID | 3 | 0 | ⬜ |
| US-008 | Create a new ticket | 3 | 0 | ⬜ |
| US-009 | Assign ticket category/priority | 3 | 0 | ⬜ |
| US-010 | Customer lookup | 3 | 0 | ⬜ |
