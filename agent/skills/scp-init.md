---
name: scp-init
description: Bootstraps a new SCP project. Use this skill at the very start whenever the user gives a project name and a requirement and asks for a proper phase wise build, or when docs/PROJECT_STATUS.md does not exist yet. It creates the agent, docs, src and tests folder structure, copies the phase skills into the project and writes the initial status board.
---

# Phase 0: Project bootstrap

Creates the skeleton so every later phase has a home.

## Preconditions

- A project name.
- A requirement in any form: one line, a paragraph, a document or a link.

If the project name is missing, ask for it. Nothing else is blocking.

## Steps

1. **Normalise the name.** Keep the display name as given. Derive a slug in kebab case for folders, for example `MediTrack` becomes `meditrack`.

2. **Create the folder tree** in the project root:

```
agent/skills/  agent/shared/
docs/1-requirements  docs/2-design  docs/2-design/diagrams
docs/3-backend  docs/4-frontend  docs/5-code-review  docs/6-testing
docs/7-security  docs/8-handover  docs/9-github  docs/10-deployment
src/backend  src/frontend
tests/e2e
```

3. **Copy the pack into the project.** Copy `SDLC_SKILL_PLAN.md` to `agent/AGENT.md`, all phase skills to `agent/skills/`, all shared references to `agent/shared/`. The project must stay self contained so another tool can pick it up later.

4. **Write the starter files** from `templates/`:
   - `docs/PROJECT_STATUS.md` with the project name and today's date, phase 0 marked ✅ DONE and phase 1 ⬜ NOT STARTED.
   - `docs/BACKLOG.md` empty with headers.
   - `docs/DECISIONS.md` empty.
   - `README.md` at the root with the project name, the one line requirement and a note that the build follows the SCP phases.
   - `.gitignore` covering `.venv/`, `node_modules/`, `.env`, `*.db`, `dist/`, `build/`, `__pycache__/`, `.pytest_cache/`, `playwright-report/`, `test-results/`, `.DS_Store`.
   - `.env.example` empty with a comment header.

5. **Capture the raw brief.** Save the user's requirement text verbatim to `docs/1-requirements/1-0_original-brief.md` with the date. Never edit it later. Phase 1 works from this file.

6. **Do not create any source code yet.** `src/backend` and `src/frontend` stay empty until phase 3 and 4.

## Quality gate

- Every folder above exists.
- `agent/skills/` contains all eleven skill files.
- `docs/PROJECT_STATUS.md` shows the correct project name and phase board.
- No file exists under `src/`.

## Handover

Report the tree that was created, then say the next command is `/scp-phase1-requirements`.
