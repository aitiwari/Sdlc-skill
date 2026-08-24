---
name: scp-phase9-github-push
description: Phase 9 of the SCP pipeline. Initialises git, verifies no secrets are committed, pushes the project to GitHub and adds a CI workflow that runs the tests. Use this skill when the user says /scp-phase9-github-push, asks to push the project to GitHub, set up the repository or add CI, or when phase 8 is done and phase 9 is not.
---

# Phase 9: GitHub push

## Preconditions

- Phase 8 ✅ DONE, tests green, README complete.
- The user has the `gh` CLI authenticated, or will create the repository manually.

## Steps

1. **Safety sweep before the first commit.** This is the last chance to catch a secret.
   ```bash
   git init 2>/dev/null
   git add -A && git status --short
   grep -rInE "(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"]{8,}" --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.venv .
   ```
   Confirm `.env`, `.venv/`, `node_modules/`, `*.db`, `dist/` and `playwright-report/` are all ignored. If anything sensitive is staged, stop and clean it before continuing.

2. **Commit history, not one giant commit.** Group the work into meaningful conventional commits, for example:
   ```
   chore: project scaffold and SCP agent pack
   docs: requirements, user stories and backlog
   docs: design document and architecture diagrams
   feat(backend): api, models and services
   feat(frontend): screens and api client
   fix: code review and security findings
   test: unit, integration and playwright suites
   docs: handover pack
   ```

3. **Create the repository and push.**
   ```bash
   gh repo create <project-slug> --public --source=. --remote=origin --push
   ```
   If `gh` is not available, print the exact manual commands for the user instead of guessing at credentials.

4. **Add CI** at `.github/workflows/ci.yml`: on push and pull request, run backend tests in the virtual environment, frontend build and unit tests, and the Playwright smoke spec. Keep it to one job per half and cache dependencies.

5. **Polish the repository page.** Description, topics, and a badge line in the README for the CI status.

6. **Write `docs/9-github/9-1_repository.md`**: the repository URL, the branch strategy, the commit convention, the CI workflow summary and how to run CI locally.

## Outputs

```
.github/workflows/ci.yml
docs/9-github/9-1_repository.md
docs/PROJECT_STATUS.md   (updated with the repository URL)
```

## Quality gate

- No secret and no ignored artefact in the pushed tree. Verify with `git ls-files | grep -E "\.env$|\.venv|node_modules"` returning nothing.
- CI workflow runs and passes on the first push.
- The repository clones and runs following the README alone.

## Handover

Give the repository URL and the CI status, then point to `/scp-phase10-vercel-deploy`.
