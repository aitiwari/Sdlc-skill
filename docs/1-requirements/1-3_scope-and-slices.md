# Scope and slice plan

Project      : Scottish Power Customer Support Dashboard
Document     : Scope and Slices
Phase        : 1
Version      : 0.1
Last updated : 2026-08-24
Status       : Draft

## Slice 1 — thin end-to-end slice

Goal: an agent can log in, see the ticket dashboard, open a ticket, update
its status and add a note. This is a genuinely end-to-end vertical slice
(auth → list → detail → write) built first, before widening.

| Story | Title |
|---|---|
| US-001 | Agent login and logout |
| US-002 | View ticket dashboard |
| US-003 | View ticket detail |
| US-004 | Update ticket status |
| US-005 | Add note to a ticket |

## Slice 2 — full minimal scope

Adds search/filter, ticket creation, categorisation and customer lookup on
top of Slice 1.

| Story | Title |
|---|---|
| US-006 | Filter tickets by status |
| US-007 | Search tickets by customer name or ticket ID |
| US-008 | Create a new ticket |
| US-009 | Assign ticket category/priority |
| US-010 | Customer lookup |

## Out of scope (this build)

- Real billing engine, meter reading integration, or payment processing
- Live chat / real-time customer messaging
- Multiple agent roles, permissions, or ticket assignment/routing
- Customer-facing portal or notifications (email/SMS)
- Reporting/analytics beyond the simple status-count summary
- Password reset, MFA
- Integration with any real Scottish Power backend system — this build uses
  seeded/mock data only

## Demo script (shown at handover)

1. Log in as a seeded support agent.
2. View the dashboard: seeded tickets across all three statuses, with the
   per-status count summary visible.
3. Filter to "open" tickets, then search for a customer by name.
4. Open a ticket: see customer info, account reference, issue detail,
   category and existing notes.
5. Change the ticket's status to "in progress" and add a note; confirm both
   changes are reflected immediately on the dashboard.
6. Create a new ticket for an existing customer, choosing a category, and
   confirm it appears on the dashboard as "open".
7. Use customer lookup to find a customer by account number.
8. Log out and confirm the dashboard requires login again.
