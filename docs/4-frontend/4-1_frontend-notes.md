# Frontend notes

Project      : Scottish Power Customer Support Dashboard
Document     : Frontend implementation notes
Phase        : 4
Version      : 0.1
Last updated : 2026-08-24
Status       : Draft

## How to run

Backend must be running first (see `docs/3-backend/3-1_backend-notes.md`).

```bash
cd src/frontend
npm install
cp .env.example .env    # VITE_API_BASE_URL=http://localhost:8000 by default
npm run dev
```

Open `http://localhost:5173`. Log in with a seeded demo agent (see backend
notes for credentials).

## Screen list

| Route | Screen | Story |
|---|---|---|
| `/login` | Login | US-001 |
| `/dashboard` | Ticket dashboard: list, status summary, filter, search | US-002, US-006, US-007 |
| `/tickets/new` | New ticket form (customer picker, subject, description, category) | US-008, US-009 |
| `/tickets/:id` | Ticket detail: customer info, status control, category, notes | US-003, US-004, US-005, US-009 |
| `/customers` | Customer lookup | US-010 |

## State approach

- `AuthContext` (React Context) holds the JWT and current agent, persisted
  to `localStorage` under `spcs.auth` so a refresh keeps the session. The
  API client (`src/api/client.ts`) keeps the token in a module-level
  variable set from the context, and is the only place that calls `fetch`.
- Every other screen uses local `useState`/`useEffect` for its own
  list/filter/search/form state — no global state library, matching the
  phase 2 design (state approach section).
- Search inputs (dashboard, customer lookup) are debounced 300ms before
  calling the API.

## Loading, empty and error states

Every data-driven screen implements all four states from the design:

- **Loading**: `LoadingState` component while a request is in flight.
- **Empty**: `EmptyState` component (no tickets match filters, no notes
  yet, no customer found).
- **Error**: `ErrorBanner` component showing the API's error message
  (network failure, 401, 404, validation errors surfaced from the
  backend's `detail` field).
- **Populated**: the real screen content.

## Component tests (Vitest + Testing Library)

```bash
cd src/frontend && npm run test
```

Result at time of writing: **8 passed**, 0 failed, across:
- `StatusSummary.test.tsx` — render test (counts displayed correctly, zero
  state renders without crashing).
- `TicketFilters.test.tsx` — interaction tests (status select and search
  input call their change handlers with correct values).
- `NoteForm.test.tsx` — interaction tests for the main form (empty
  submission is blocked with a validation message; a valid submission is
  trimmed, passed to `onSubmit`, and clears the field).
- `LoginPage.test.tsx` — render test plus a validation interaction test
  (submitting with empty fields shows both field errors and does not call
  login).

## Build

```bash
npm run build
```

Result at time of writing: succeeds — `tsc -b && vite build` produces
`dist/` (`index.html`, one CSS bundle ~17KB, one JS bundle ~252KB
pre-gzip). Type-check (`tsc -b`) is clean with no errors.

## End-to-end manual verification

Before closing this phase, the full Slice 1 + Slice 2 flow was driven
against the live backend with a headless browser: login (success and
failure), dashboard load with status counts, status filter, customer-name
search, opening a ticket, changing its status, adding a note, creating a
new ticket via the customer picker, customer lookup by account number, and
logout. All steps completed successfully with the expected data changes
confirmed in the backend logs (every request returned its designed status
code). This is a manual verification pass, not the automated Playwright
suite — that is added in phase 6 per the pipeline's phase split.

## Deviations from the design, with reason

1. **Tailwind CSS v4**, not v3. `npm create vite` plus `npm install
   tailwindcss` pulled the current major version (4.x), which configures
   via `@import "tailwindcss"` and `@theme` tokens in CSS rather than a
   `tailwind.config.js` file plus `content` globs. Functionally
   equivalent to the phase 2 choice (same utility-class approach); no
   API or screen changed as a result. Theme tokens (brand purple,
   accent amber, status colors) are defined in `src/styles/index.css`.
2. **Category is editable on the ticket detail page**, not just shown as
   a badge. The phase 1 backlog task (TASK-029) called for "category
   selector on new-ticket form and detail page", so the detail page's
   category `<select>` calls `PATCH /tickets/{id}/category` on change,
   matching that task's intent more precisely than the design document's
   traceability table implied (which listed the detail screen only under
   status, not category).
3. **CORS origin must be set explicitly for non-`localhost` hosts.** The
   backend's default `CORS_ORIGINS=http://localhost:5173` only matches
   the frontend when both are addressed as `localhost`; running either
   side against `127.0.0.1` requires adding that origin too. Documented
   here since it surfaced during the end-to-end verification pass, not a
   code change (`.env.example` already exposes the setting).

## What's deferred

- The automated Playwright e2e suite (phase 6).
- CI (GitHub Actions) — deliberately not added in this build, see
  ADR-002.
