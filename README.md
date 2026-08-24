# Scottish Power Customer Support Dashboard

A minimal-feature customer support dashboard for Scottish Power (a UK energy
supplier). It lets support agents log in, view and manage customer support
tickets, look up customer accounts, and track ticket status through
resolution.

This build follows the **SCP phase-controlled SDLC pipeline**: requirements
and user stories, design and architecture, backend, frontend, code review,
testing, security review, bug fix and handover, then a GitHub push. Progress
is tracked phase by phase in [`docs/PROJECT_STATUS.md`](docs/PROJECT_STATUS.md),
with the backlog in [`docs/BACKLOG.md`](docs/BACKLOG.md) and architecture
decisions in [`docs/DECISIONS.md`](docs/DECISIONS.md).

The original requirement brief is captured verbatim in
[`docs/1-requirements/1-0_original-brief.md`](docs/1-requirements/1-0_original-brief.md).

## Repository layout

```
agent/            SCP skill pack copied into the project so any tool can continue the build
docs/             requirements, design, review, testing, security and handover docs, phase by phase
src/backend/      API layer (added in phase 3)
src/frontend/     React dashboard (added in phase 4)
tests/e2e/        Playwright end-to-end specs (added in phase 6)
```

## Note on repository origin

This repository originally held the canonical source for a separate, reusable
**Codex SDLC skill** (`.agents/skills/sdlc/SKILL.md`) — a phase-based workflow
guide for Codex, unrelated to the Scottish Power app itself. That skill
definition is preserved under [`.agents/`](.agents/) and documented in
[`docs/CODEX_SDLC_SKILL.md`](docs/CODEX_SDLC_SKILL.md) so it is not lost by
this build.

*This is a demo/portfolio build. "Scottish Power" is used as a fictional
branding reference for a UK energy-utility theme; it is not affiliated with
or endorsed by the real Scottish Power company, and no real trademarked
assets are used.*
