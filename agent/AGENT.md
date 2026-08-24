# SDLC_SKILL_PLAN

**SCP = Skill Controlled Pipeline.** A reusable, tool agnostic SDLC skill pack. Give it a project name plus a short requirement, and it builds the project phase by phase with proper documentation, code, tests and deployment.

Works with Claude Code, Claude.ai, OpenAI Codex, GitHub Copilot, Cursor and any agent that can read markdown instructions and write files.

---

## 1. How it is triggered

The user says something like:

> "Project name: **MediTrack**. Requirement: a small app where a clinic can add patients and record vitals, with a simple dashboard."

The agent then:

1. Runs `/scp-init` to create the project skeleton and copy the skill pack into `agent/`.
2. Runs `/scp-phase1-requirements`, then stops and reports.
3. Waits for the user to say "next" (or "run all phases" to continue without stopping).
4. Repeats through phase 10, updating `docs/PROJECT_STATUS.md` after every phase.

**Golden rule: one phase per run.** Never jump ahead. Never start phase N+1 while phase N is not marked ✅ DONE.

---

## 2. Phase table

| # | Phase | Skill | Main output folder | Status |
|---|---|---|---|---|
| 0 | Project bootstrap | `/scp-init` | `agent/`, `docs/`, `src/` | ⬜ NOT STARTED |
| 1 | Requirements and user stories | `/scp-phase1-requirements` | `docs/1-requirements/` | ⬜ NOT STARTED |
| 2 | Design and tech architecture | `/scp-phase2-design` | `docs/2-design/` | ⬜ NOT STARTED |
| 3 | Backend coding | `/scp-phase3-backend` | `src/backend/`, `docs/3-backend/` | ⬜ NOT STARTED |
| 4 | Frontend coding | `/scp-phase4-frontend` | `src/frontend/`, `docs/4-frontend/` | ⬜ NOT STARTED |
| 5 | Code review | `/scp-phase5-code-review` | `docs/5-code-review/` | ⬜ NOT STARTED |
| 6 | Testing | `/scp-phase6-testing` | `tests/`, `docs/6-testing/` | ⬜ NOT STARTED |
| 7 | Security testing | `/scp-phase7-security` | `docs/7-security/` | ⬜ NOT STARTED |
| 8 | Bug fix and handover | `/scp-phase8-bugfix-handover` | `docs/8-handover/` | ⬜ NOT STARTED |
| 9 | GitHub push | `/scp-phase9-github-push` | `docs/9-github/` | ⬜ NOT STARTED |
| 10 | Vercel deployment | `/scp-phase10-vercel-deploy` | `docs/10-deployment/` | ⬜ NOT STARTED |

Status values used everywhere: ⬜ NOT STARTED, 🟨 IN PROGRESS, ✅ DONE, ⛔ BLOCKED, ⏭️ SKIPPED.

---

## 3. Target project layout

```
<project-root>/
├── agent/
│   ├── AGENT.md                      copy of this plan, pinned for the project
│   ├── skills/
│   │   ├── scp-init/SKILL.md
│   │   ├── scp-phase1-requirements/SKILL.md
│   │   └── ... phases 2 to 10
│   └── shared/
│       ├── developer-guidelines.md
│       ├── tech-stack-recommendations.md
│       ├── documentation-standards.md
│       └── status-protocol.md
├── docs/
│   ├── PROJECT_STATUS.md             single source of truth for progress
│   ├── BACKLOG.md                    user stories and subtasks, live status
│   ├── DECISIONS.md                  short decision log (ADR style)
│   ├── 1-requirements/
│   ├── 2-design/
│   ├── 3-backend/
│   ├── 4-frontend/
│   ├── 5-code-review/
│   ├── 6-testing/
│   ├── 7-security/
│   ├── 8-handover/
│   ├── 9-github/
│   └── 10-deployment/
├── src/
│   ├── backend/                      API, services, data layer
│   └── frontend/                     UI app
├── tests/
│   └── e2e/                          Playwright, minimal showcase suite
├── .env.example
├── .gitignore
└── README.md
```

Unit tests live next to the code they test (`src/backend/tests/`, `src/frontend/src/**/*.test.tsx`). Only end to end tests sit in the top level `tests/` folder.

---

## 4. Non negotiable rules

1. **No global installs.** Python always uses a project local virtual environment at `src/backend/.venv`. Node always uses the local `node_modules`. Never run `pip install` or `npm install -g` outside the project.
2. **Docs before code.** Phase 1 and 2 must be ✅ DONE before any file is written under `src/`.
3. **Modular code.** Small files, clear layers, no god files. See `shared/developer-guidelines.md`.
4. **Status is updated in the same run as the work.** A phase is not finished until `docs/PROJECT_STATUS.md` and `docs/BACKLOG.md` reflect it.
5. **Rapid development.** Prefer the smallest thing that works end to end. Ship a thin vertical slice first, then widen it.
6. **Secrets never enter the repo.** Only `.env.example` with placeholder values.
7. **Word documents** are produced for the design document and the test case document unless the user asks for markdown only. Everything else stays in markdown.
8. **Recommend, do not assume.** If the requirement does not fix the tech stack, present a short recommended stack and ask once. If the user does not answer, use the defaults in `shared/tech-stack-recommendations.md` and record the choice in `docs/DECISIONS.md`.

---

## 5. Traceability chain

Every artefact carries an ID so work can be traced from requirement to deployment.

```
REQ-001  (docs/1-requirements/1-1_requirements-spec.md)
   └── US-004  user story (docs/1-requirements/1-2_user-stories.md)
         └── TASK-012  subtask (docs/BACKLOG.md)
               └── commit + file path (src/backend/app/routers/patients.py)
                     └── TC-021  test case (docs/6-testing/)
```

Requirement IDs are `REQ-nnn`, stories `US-nnn`, tasks `TASK-nnn`, decisions `ADR-nnn`, review findings `CR-nnn`, security findings `SEC-nnn`, bugs `BUG-nnn`, test cases `TC-nnn`.

---

## 6. Phase contract

Every phase skill follows the same shape, so any agent can run it:

- **Preconditions** — which phases must already be ✅ DONE, which files must exist.
- **Inputs** — files the agent must read before starting.
- **Steps** — the ordered work.
- **Outputs** — exact file paths created or updated.
- **Quality gate** — the checks that must pass.
- **Status update** — what to write into `PROJECT_STATUS.md` and `BACKLOG.md`.
- **Handover** — a short summary to the user, plus the next command to run.

If a precondition fails, the agent stops, marks the phase ⛔ BLOCKED with a reason, and tells the user exactly what is missing.

---

## 7. Scope discipline

This pack is built for rapid delivery, not for enterprise gold plating:

- Code review fixes only **high** and **medium** findings, and documents one or two of them fully as a showcase. Low findings are logged, not fixed.
- Automation testing is **minimal by design**: a handful of Playwright specs covering the happy path and one failure path.
- Security testing is a practical OWASP style pass, not a penetration test.
- Deployment targets free tiers first (Vercel plus a hosted free database) so the project is live quickly.

---

## 8. Installing the pack

See `README.md` in this folder for Claude Code, Claude.ai, Codex, Copilot and Cursor instructions.
