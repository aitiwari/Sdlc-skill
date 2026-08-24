# USER STORIES

Project      : Scottish Power Customer Support Dashboard
Document     : User Stories and Subtasks
Phase        : 1
Version      : 0.1
Last updated : 2026-08-24

## Epics

| Epic | Title | Stories |
|---|---|---|
| EP-01 | Authentication | US-001 |
| EP-02 | Ticket dashboard and management | US-002, US-003, US-004, US-005, US-006, US-007, US-008, US-009 |
| EP-03 | Customer lookup | US-010 |

---

## US-001 Agent login and logout

- **Epic**: EP-01
- **Requirement**: REQ-001, REQ-011
- **Priority**: Must
- **Estimate**: S
- **Status**: ⬜ NOT STARTED

**Story**

As a support agent, I want to log in with my email and password and log out
when I'm done, so that only authorised staff can access customer data.

**Acceptance criteria**

1. Given valid credentials, when I submit the login form, then I am taken to the ticket dashboard.
2. Given invalid credentials, when I submit the login form, then I see an error and stay on the login page.
3. Given I am logged in, when I click logout, then my session ends and I am returned to the login page.

**Subtasks**

| Task | Description | Layer | Phase | Status |
|---|---|---|---|---|
| TASK-001 | Auth API: POST /auth/login issuing a JWT, password hashing with bcrypt | backend | 3 | ⬜ |
| TASK-002 | Auth API: POST /auth/logout / token invalidation on client | backend | 3 | ⬜ |
| TASK-003 | Login page UI with form validation and error display | frontend | 4 | ⬜ |
| TASK-004 | Auth context/route guard so dashboard routes require a valid session | frontend | 4 | ⬜ |
| TASK-005 | Unit tests for login success, login failure, logout | test | 6 | ⬜ |

**Out of scope for this story**

- Password reset / forgot password flow
- Multi-factor authentication
- Role-based permissions

---

## US-002 View ticket dashboard

- **Epic**: EP-02
- **Requirement**: REQ-002, REQ-012
- **Priority**: Must
- **Estimate**: M
- **Status**: ⬜ NOT STARTED

**Story**

As a support agent, I want to see all support tickets in one list with their
status, priority and customer, so that I know what needs attention.

**Acceptance criteria**

1. Given tickets exist, when I open the dashboard, then I see each ticket's customer name, status, category/priority and last-updated time.
2. Given tickets exist, when I open the dashboard, then I see a count of tickets per status.
3. Given no tickets exist, when I open the dashboard, then I see an empty state message.

**Subtasks**

| Task | Description | Layer | Phase | Status |
|---|---|---|---|---|
| TASK-006 | Ticket API: GET /tickets returning list with customer + status summary | backend | 3 | ⬜ |
| TASK-007 | Dashboard page: ticket table/list component | frontend | 4 | ⬜ |
| TASK-008 | Status count summary component | frontend | 4 | ⬜ |
| TASK-009 | Unit tests for ticket list endpoint and empty state | test | 6 | ⬜ |

**Out of scope for this story**

- Pagination beyond a simple client-side list (fine for seeded demo data volume)
- Sorting by arbitrary columns

---

## US-003 View ticket detail

- **Epic**: EP-02
- **Requirement**: REQ-005
- **Priority**: Must
- **Estimate**: M
- **Status**: ⬜ NOT STARTED

**Story**

As a support agent, I want to open a ticket and see the full customer and
issue detail plus its note history, so that I have full context before
acting.

**Acceptance criteria**

1. Given a ticket exists, when I open it from the dashboard, then I see customer name, account number, issue description, category, priority, status and all notes in chronological order (newest first).
2. Given a ticket ID that doesn't exist, when I navigate to it directly, then I see a not-found message.

**Subtasks**

| Task | Description | Layer | Phase | Status |
|---|---|---|---|---|
| TASK-010 | Ticket API: GET /tickets/{id} with customer and notes joined | backend | 3 | ⬜ |
| TASK-011 | Ticket detail page UI | frontend | 4 | ⬜ |
| TASK-012 | Unit tests for detail endpoint incl. not-found case | test | 6 | ⬜ |

**Out of scope for this story**

- Editing customer details from the ticket view

---

## US-004 Update ticket status

- **Epic**: EP-02
- **Requirement**: REQ-007
- **Priority**: Must
- **Estimate**: S
- **Status**: ⬜ NOT STARTED

**Story**

As a support agent, I want to change a ticket's status, so that the team
knows whether it's still being worked or is resolved.

**Acceptance criteria**

1. Given an open ticket, when I set its status to "in progress" or "resolved", then the change is saved and shown on both the detail view and the dashboard.
2. Given an invalid status value, when the API receives it, then it is rejected with a validation error.

**Subtasks**

| Task | Description | Layer | Phase | Status |
|---|---|---|---|---|
| TASK-013 | Ticket API: PATCH /tickets/{id}/status with enum validation | backend | 3 | ⬜ |
| TASK-014 | Status control (dropdown/buttons) on ticket detail page | frontend | 4 | ⬜ |
| TASK-015 | Unit tests for valid and invalid status transitions | test | 6 | ⬜ |

**Out of scope for this story**

- Workflow rules restricting which status transitions are allowed

---

## US-005 Add note to a ticket

- **Epic**: EP-02
- **Requirement**: REQ-008
- **Priority**: Must
- **Estimate**: S
- **Status**: ⬜ NOT STARTED

**Story**

As a support agent, I want to add a note to a ticket, so that the next agent
who picks it up has full context.

**Acceptance criteria**

1. Given I am viewing a ticket, when I submit a non-empty note, then it appears at the top of the note history with my name and a timestamp.
2. Given I submit an empty note, when I click add, then the submission is blocked with a validation message.

**Subtasks**

| Task | Description | Layer | Phase | Status |
|---|---|---|---|---|
| TASK-016 | Ticket API: POST /tickets/{id}/notes | backend | 3 | ⬜ |
| TASK-017 | Note entry form and note history list on ticket detail page | frontend | 4 | ⬜ |
| TASK-018 | Unit tests for note creation incl. empty-body rejection | test | 6 | ⬜ |

**Out of scope for this story**

- Editing or deleting existing notes

---

## US-006 Filter tickets by status

- **Epic**: EP-02
- **Requirement**: REQ-003
- **Priority**: Must
- **Estimate**: S
- **Status**: ⬜ NOT STARTED

**Story**

As a support agent, I want to filter the ticket list by status, so that I
can focus on tickets that still need work.

**Acceptance criteria**

1. Given tickets of mixed status, when I select the "open" filter, then only open tickets are shown.
2. Given a filter is active, when I clear it, then all tickets are shown again.

**Subtasks**

| Task | Description | Layer | Phase | Status |
|---|---|---|---|---|
| TASK-019 | Ticket API: GET /tickets?status= query param support | backend | 3 | ⬜ |
| TASK-020 | Status filter control on dashboard | frontend | 4 | ⬜ |
| TASK-021 | Unit tests for status filter query | test | 6 | ⬜ |

**Out of scope for this story**

- Multi-select filters, saved filter presets

---

## US-007 Search tickets by customer name or ticket ID

- **Epic**: EP-02
- **Requirement**: REQ-004
- **Priority**: Must
- **Estimate**: S
- **Status**: ⬜ NOT STARTED

**Story**

As a support agent, I want to search tickets by customer name or ticket ID,
so that I can find a specific enquiry quickly.

**Acceptance criteria**

1. Given a matching customer name substring, when I search, then only matching tickets appear.
2. Given a search term with no matches, when I search, then I see an empty results message.

**Subtasks**

| Task | Description | Layer | Phase | Status |
|---|---|---|---|---|
| TASK-022 | Ticket API: GET /tickets?q= search across customer name and ticket ID | backend | 3 | ⬜ |
| TASK-023 | Search input on dashboard | frontend | 4 | ⬜ |
| TASK-024 | Unit tests for search matching and no-match case | test | 6 | ⬜ |

**Out of scope for this story**

- Fuzzy/typo-tolerant search

---

## US-008 Create a new ticket

- **Epic**: EP-02
- **Requirement**: REQ-006
- **Priority**: Must
- **Estimate**: M
- **Status**: ⬜ NOT STARTED

**Story**

As a support agent, I want to create a new ticket for an existing customer,
so that a new enquiry is logged and tracked.

**Acceptance criteria**

1. Given an existing customer, when I submit a new ticket with subject, description and category, then it appears on the dashboard with status "open".
2. Given required fields are missing, when I submit the form, then I see field-level validation errors and no ticket is created.

**Subtasks**

| Task | Description | Layer | Phase | Status |
|---|---|---|---|---|
| TASK-025 | Ticket API: POST /tickets with validation | backend | 3 | ⬜ |
| TASK-026 | New ticket form (customer picker, subject, description, category) | frontend | 4 | ⬜ |
| TASK-027 | Unit tests for creation success and validation failure | test | 6 | ⬜ |

**Out of scope for this story**

- Creating a new customer inline from the ticket form (customer must already exist)

---

## US-009 Assign ticket category/priority

- **Epic**: EP-02
- **Requirement**: REQ-010
- **Priority**: Must
- **Estimate**: S
- **Status**: ⬜ NOT STARTED

**Story**

As a support agent, I want to set a ticket's category, so that the type of
issue is clear at a glance.

**Acceptance criteria**

1. Given a ticket, when I choose a category from {billing, power outage, meter query, general enquiry}, then it is saved and shown on the dashboard and detail view.
2. Given an unsupported category value, when the API receives it, then it is rejected with a validation error.

**Subtasks**

| Task | Description | Layer | Phase | Status |
|---|---|---|---|---|
| TASK-028 | Category enum validation on create/update ticket endpoints | backend | 3 | ⬜ |
| TASK-029 | Category selector on new-ticket form and detail page, category badge on dashboard | frontend | 4 | ⬜ |
| TASK-030 | Unit tests for category validation | test | 6 | ⬜ |

**Out of scope for this story**

- Custom/free-text categories

---

## US-010 Customer lookup

- **Epic**: EP-03
- **Requirement**: REQ-009
- **Priority**: Must
- **Estimate**: M
- **Status**: ⬜ NOT STARTED

**Story**

As a support agent, I want to look up a customer by account number or name,
so that I can confirm who I'm speaking with and see their tickets.

**Acceptance criteria**

1. Given a valid account number, when I search, then the matching customer's details are shown.
2. Given a partial name match, when I search, then all matching customers are listed.
3. Given no match, when I search, then I see a "no customer found" message.

**Subtasks**

| Task | Description | Layer | Phase | Status |
|---|---|---|---|---|
| TASK-031 | Customer API: GET /customers?q= matching account_number or name | backend | 3 | ⬜ |
| TASK-032 | Customer lookup page/panel with search and results list | frontend | 4 | ⬜ |
| TASK-033 | Unit tests for customer lookup matching and no-match case | test | 6 | ⬜ |

**Out of scope for this story**

- Editing customer records
- Creating new customers from this screen
