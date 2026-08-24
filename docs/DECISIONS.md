# DECISION LOG

Short ADR entries. One block per decision.

## ADR-001 Run mode and deployment target

- **Date**: 2026-08-24
- **Phase**: 0
- **Status**: Accepted
- **Context**: Project start required confirming how the SCP pipeline should run and whether to deploy live.
- **Options considered**: Step mode with checkpoints; Auto mode running phases back to back; deploy to Vercel vs. GitHub push only.
- **Decision**: Run in Auto mode, pausing only for blockers or real decisions. Push completed code to GitHub (phase 9) and skip live Vercel deployment (phase 10).
- **Consequences**: Faster delivery with fewer checkpoints. The app will not be live on a public URL; the user reviews and deploys manually if desired later.

## ADR-002 Technology stack

- **Date**: 2026-08-24
- **Phase**: 2
- **Status**: Accepted
- **Context**: The brief did not fix a technology stack. The product is a straightforward CRUD ticket-management tool with no AI/LLM component, moderate data volume (seeded demo data), and a preference (ADR-001) for GitHub push without live deployment. `tech-stack-recommendations.md` documents defaults for exactly this situation.
- **Options considered**:
  - Backend: Python 3.11 + FastAPI + SQLModel (fast to ship, typed, auto OpenAPI docs) vs. .NET 8 Minimal API + EF Core (no .NET estate or requirement here, rejected).
  - Frontend: React 18 + Vite + TypeScript + Tailwind (fast to ship, minimal boilerplate) vs. Angular 17 + Angular Material (no existing Angular estate, rejected).
  - Database: SQLite file (zero-config, sufficient for a single-instance demo/local build) vs. Postgres on Neon/Supabase (only needed for multi-writer or real deployment, not required since no live deploy is planned; documented as the upgrade path).
  - Auth: Simple JWT with local users (sufficient for a single-role internal tool) vs. Auth0/Clerk/Entra ID (unnecessary complexity for a demo build with no real user directory).
  - Tests: pytest + Vitest + Playwright (matches the stack, minimal E2E set as required by the pipeline's scope discipline).
- **Decision**: Backend = Python 3.11 + FastAPI + SQLModel. Frontend = React 18 + Vite + TypeScript + Tailwind CSS. Database = SQLite (file, local). Auth = JWT with local agent accounts, bcrypt-hashed passwords. No LLM/vector store — not needed for this product. Unit tests = pytest (backend) + Vitest (frontend). E2E = Playwright, 3-5 specs. CI = none added in this build (GitHub Actions deferred; not required for a GitHub-push-only delivery). Hosting = not deployed in this build per ADR-001; Vercel (frontend) + Render (API) documented as the future deployment path if the user chooses to run phase 10 later.
- **Consequences**: Very fast to build and run locally with a single command per side. SQLite means no external database dependency, but the app is single-instance only; moving to Postgres is a one-line connection-string change if deployment is added later (SQLModel/SQLAlchemy abstracts the dialect). No CI means test regressions are only caught by running tests locally/manually — acceptable for this build's scope, revisit if the repo moves to active multi-contributor development.
