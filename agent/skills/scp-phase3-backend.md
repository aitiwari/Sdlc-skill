---
name: scp-phase3-backend
description: Phase 3 of the SCP pipeline. Builds the backend from the phase 2 design, in a project local virtual environment, with a modular layered structure, working endpoints, seed data and unit tests for the core services. Use this skill when the user says /scp-phase3-backend, asks to build the API or server side, or when phase 2 is done and phase 3 is not.
---

# Phase 3: Backend coding

## Preconditions

- Phase 2 ✅ DONE, design document and folder structure exist.
- Stack decision recorded in `docs/DECISIONS.md`.

## Inputs

- `docs/2-design/2-1_design-document.md` and `2-2_folder-structure.md`
- `docs/BACKLOG.md` backend tasks
- `agent/shared/developer-guidelines.md` (read this before writing any code)

## Steps

1. **Set up the environment locally, never globally.**

   Python:
   ```bash
   cd src/backend
   python -m venv .venv
   source .venv/bin/activate
   pip install fastapi "uvicorn[standard]" sqlmodel pydantic-settings python-dotenv
   pip freeze > requirements.txt
   ```
   .NET:
   ```bash
   cd src/backend && dotnet new webapi -o Api && dotnet restore
   ```
   Confirm in the output that the virtual environment path is inside the project.

2. **Create the layered skeleton** exactly as in `2-2_folder-structure.md`: `app/main.py`, `app/core/`, `app/models/`, `app/schemas/`, `app/routers/`, `app/services/`, `app/db/`, `tests/`.

3. **Build in this order**, so the app is runnable at every step:
   1. Config and logging (`app/core/config.py`, `app/core/logging.py`).
   2. Database session and models.
   3. Health endpoint `/api/v1/health`.
   4. Slice 1 endpoints, one resource at a time: schema, service, router, wire into `main.py`.
   5. Seed script `app/db/seed.py` with demo data.

4. **Work task by task.** Take the next ⬜ backend task from `docs/BACKLOG.md`, set it 🟨, implement it, add its unit test, then set it ✅ with the file paths in the row. Never batch ten tasks and update the backlog once at the end.

5. **Write unit tests as you go** in `src/backend/tests/`, mirroring the `app/` structure. Each service gets a happy path test and one edge or failure test. Run them:
   ```bash
   cd src/backend && source .venv/bin/activate && pytest -q
   ```

6. **Write `src/backend/.env.example`** with every variable the app reads, placeholder values only.

7. **Write `docs/3-backend/3-1_backend-notes.md`**: how to run it, the endpoint list as built, deviations from the design with the reason, and anything deferred.

## Outputs

```
src/backend/**                     working API with tests
src/backend/requirements.txt
src/backend/.env.example
docs/3-backend/3-1_backend-notes.md
docs/BACKLOG.md, docs/PROJECT_STATUS.md   (updated)
```

## Quality gate

- The server starts with one documented command and `/api/v1/health` returns 200.
- Every Slice 1 endpoint from the design exists and returns the designed shape.
- `pytest` passes with no failures.
- No secrets, no `print` statements, no business logic inside routers.
- `.venv/` is not tracked by git.

## Handover

Show the run command, the endpoint list with sample responses, the test result line, then point to `/scp-phase4-frontend`.
