# Original brief

Date: 2026-08-24

Captured verbatim from the user request. This file is never edited after
capture; phase 1 works from it.

---

> Create app using sdlc flow
> Customer support dashboard
>
> Customer support for Scottish power minimal features

## Context given alongside the brief (from the invocation)

Project name: Scottish Power Customer Support Dashboard

Requirement: Build a minimal-feature customer support dashboard for Scottish
Power (a UK energy supplier). Core purpose: let support agents view and
manage customer support tickets/enquiries efficiently.

Suggested minimal scope (adjust during requirements phase as needed):
- Agent login/authentication
- Dashboard view listing customer support tickets (status: open, in
  progress, resolved)
- Ticket detail view (customer info, issue description, energy account
  reference, conversation/notes history)
- Create/update ticket status and add agent notes
- Basic search/filter tickets (by status, customer name, ticket ID)
- Simple customer lookup (account number, name)
- Basic priority levels (e.g. billing issue, power outage, meter query,
  general enquiry)

Keep it minimal — no complex billing engine, no live chat, no payment
processing. Focus on a clean, usable ticket-management dashboard for a
support team, themed appropriately for an energy utility company (Scottish
Power branding colors as placeholder, not real trademarked assets).

## Run-mode decisions confirmed with the user (phase 0)

- Run mode: **Auto** — phases run back to back, pausing only for blockers or
  real decisions.
- Deployment target: **GitHub push only** (phase 9). Phase 10 (Vercel live
  deployment) is **skipped** per user choice.
