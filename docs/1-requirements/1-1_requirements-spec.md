# REQUIREMENTS SPECIFICATION

Project      : Scottish Power Customer Support Dashboard
Document     : Requirements Specification
Phase        : 1
Version      : 0.1
Last updated : 2026-08-24
Status       : Draft

## 1. Purpose

An internal dashboard that lets Scottish Power customer support agents log
in, see all open customer enquiries in one place, look up a customer's
account, and work a ticket through to resolution by updating its status and
recording notes. The product is a minimal, focused ticket-management tool —
not a full CRM, not a billing system, and not a customer-facing portal.

## 2. Scope

**In scope**
- Agent authentication (single role: Support Agent)
- Ticket dashboard: list, filter by status, search by customer name or
  ticket ID
- Ticket detail view: customer info, account reference, issue description,
  category/priority, status, chronological note history
- Create a new ticket for a customer
- Update ticket status and add notes
- Assign a category/priority to a ticket
- Customer lookup by account number or name

**Out of scope**
- Real billing engine, meter reading integration, or payment processing
- Live chat or real-time messaging with customers
- Multi-role permissions (managers, admins, team leads) or team assignment/routing
- Email/SMS notifications to customers
- Reporting/analytics dashboards beyond simple status counts
- Integration with real Scottish Power systems (this build uses seeded/mock data)

## 3. Actors

| Actor | Description | Main goal |
|---|---|---|
| Support Agent | Scottish Power customer support staff member | Resolve customer enquiries efficiently by tracking tickets to closure |

## 4. Assumptions and open questions

| ID | Assumption or question | Impact if wrong | Answer |
|---|---|---|---|
| A-01 | Single agent role is sufficient; no manager/admin tier needed for a minimal build | Would need a permissions/roles model and admin views | Assumed: single "Support Agent" role, all agents see all tickets |
| A-02 | No real Scottish Power system integration; data is seeded/mock for this build | Would need real API credentials and integration work | Assumed: mock/seeded data only, documented as such in the UI/README |
| A-03 | No fixed technology stack was specified by the user | Would need to redo phase 2 stack choice | Assumed: stack chosen in phase 2 per `tech-stack-recommendations.md`, optimised for a fast, free-tier-deployable build |
| A-04 | No hosting/deployment deadline was given | N/A, informs phase 10 | Assumed: no fixed deadline; user chose GitHub push only, no live deployment required |
| A-05 | "Scottish Power" branding is used as a themed color palette only, not real trademarked logos/assets | Legal/brand risk if real assets were used | Confirmed with user: placeholder branding only, explicitly not affiliated with the real company |

## 5. Functional requirements

| ID | Requirement | Priority | Acceptance signal |
|---|---|---|---|
| REQ-001 | The system shall authenticate an agent using an email and password before granting dashboard access. | Must | Invalid credentials are rejected with an error; valid credentials open the dashboard |
| REQ-002 | The system shall display a dashboard listing all support tickets with customer name, status, priority and last-updated time. | Must | Dashboard loads and shows all seeded tickets |
| REQ-003 | The system shall let an agent filter the ticket list by status (open, in progress, resolved). | Must | Selecting a status filter shows only matching tickets |
| REQ-004 | The system shall let an agent search tickets by customer name or ticket ID. | Must | Typing a search term narrows the list to matching tickets |
| REQ-005 | The system shall show a ticket detail view containing customer info, energy account reference, issue description, category/priority, status and the full note history in chronological order. | Must | Opening a ticket shows all listed fields |
| REQ-006 | The system shall let an agent create a new ticket for an existing customer, capturing subject, description and category. | Must | A submitted new-ticket form appears on the dashboard with status "open" |
| REQ-007 | The system shall let an agent change a ticket's status among open, in progress and resolved. | Must | Status change is saved and reflected on the dashboard and detail view |
| REQ-008 | The system shall let an agent add a timestamped note to a ticket. | Must | New note appears at the top of the note history with agent name and timestamp |
| REQ-009 | The system shall let an agent look up a customer by account number or customer name. | Must | Matching customer record(s) are returned |
| REQ-010 | The system shall let an agent assign a category to a ticket from a fixed list: billing issue, power outage, meter query, general enquiry. | Must | Category is saved and shown on the dashboard and detail view |
| REQ-011 | The system shall let an authenticated agent log out, ending their session. | Must | After logout, dashboard routes require re-authentication |
| REQ-012 | The system shall show a count of tickets per status on the dashboard. | Should | Counts update when a ticket's status changes |

Priority uses MoSCoW: Must, Should, Could, Won't.

## 6. Non functional requirements

| ID | Category | Requirement | Target |
|---|---|---|---|
| NFR-001 | Performance | Ticket list and search endpoints respond within | 500 ms for up to 200 seeded tickets |
| NFR-002 | Security | Agent passwords are stored | hashed with bcrypt, never plaintext |
| NFR-003 | Security | Ticket and customer API routes require | a valid auth token on every request |
| NFR-004 | Usability | An agent can go from dashboard to updating a ticket's status in | 3 clicks or fewer |
| NFR-005 | Availability | Local backend and frontend each start with | one command (`uvicorn`/`npm run dev` or equivalent) |
| NFR-006 | Compatibility | Dashboard is usable on | latest Chrome, Firefox and Edge desktop viewports (≥1280px) |

## 7. Data requirements

| Entity | Key fields | Notes |
|---|---|---|
| Agent | id, name, email (unique), password_hash, created_at | Support staff who log in |
| Customer | id, name, account_number (unique), email, phone | Scottish Power customer account holder |
| Ticket | id, customer_id (FK), subject, description, category, priority, status, assigned_agent_id (FK, nullable), created_at, updated_at | category ∈ {billing, outage, meter, general}; status ∈ {open, in_progress, resolved} |
| Note | id, ticket_id (FK), agent_id (FK), body, created_at | Chronological note history on a ticket |

## 8. Integration and external dependencies

| System | Direction | Protocol | Notes |
|---|---|---|---|
| None | — | — | This build uses only its own database, seeded with mock customers and tickets. No real Scottish Power system is integrated. |

## 9. Constraints

- No fixed technology stack given; chosen in phase 2 for rapid, free-tier deployability.
- No real payment, billing or metering integration in scope.
- No budget or hard deadline specified.
- Branding is a themed placeholder only, not the real Scottish Power trademarked identity.

## 10. Traceability

| REQ | Stories | Status |
|---|---|---|
| REQ-001 | US-001 | ⬜ |
| REQ-002 | US-002 | ⬜ |
| REQ-003 | US-006 | ⬜ |
| REQ-004 | US-007 | ⬜ |
| REQ-005 | US-003 | ⬜ |
| REQ-006 | US-008 | ⬜ |
| REQ-007 | US-004 | ⬜ |
| REQ-008 | US-005 | ⬜ |
| REQ-009 | US-010 | ⬜ |
| REQ-010 | US-009 | ⬜ |
| REQ-011 | US-001 | ⬜ |
| REQ-012 | US-002 | ⬜ |
