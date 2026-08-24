---
name: scp-phase6-testing
description: Phase 6 of the SCP pipeline. Completes unit tests, adds a minimal Playwright end to end suite and produces the test case document in markdown and Word. Use this skill when the user says /scp-phase6-testing, asks for test cases, a test plan, automation tests or Playwright coverage, or when phase 5 is done and phase 6 is not.
---

# Phase 6: Testing

Automation here is deliberately small. The aim is a working, demonstrable test pipeline, not full coverage.

## Preconditions

- Phase 5 ✅ DONE, code review fixes applied.

## Inputs

- `docs/1-requirements/1-2_user-stories.md` (acceptance criteria are the source of test cases)
- Existing tests under `src/backend/tests/` and `src/frontend/src/`
- Template: `test-cases.md`

## Steps

1. **Write the test case document** `docs/6-testing/6-1_test-cases.md` from the template. Derive `TC-nnn` cases directly from acceptance criteria. Cover positive, negative and boundary cases for each Slice 1 story. Mark which cases are automated.

2. **Close unit test gaps.** Every service in `src/backend/app/services/` needs at least a happy path and a failure test. Every form component needs a validation test. Run and record:
   ```bash
   cd src/backend && source .venv/bin/activate && pytest -q --cov=app
   cd src/frontend && npm run test
   ```

3. **Add integration tests** for the main API flows using the framework test client, in `src/backend/tests/integration/`. Keep them to the Slice 1 endpoints.

4. **Add the minimal Playwright suite** in `tests/e2e/`:
   ```bash
   cd <project-root>
   npm init -y                      # only if no root package.json
   npm install -D @playwright/test
   npx playwright install chromium
   ```
   Write three to five specs only:
   - `01-smoke.spec.ts`: the app loads and the main screen renders.
   - `02-happy-path.spec.ts`: the primary user journey from start to finish.
   - `03-validation.spec.ts`: one failure path, for example submitting an invalid form shows an error.

   Keep selectors stable by adding `data-testid` attributes rather than matching on text. Config in `playwright.config.ts` with `baseURL` from an environment variable and a `webServer` block so the app starts automatically.

5. **Run everything and record results** in the results summary table of the test document, with real numbers.

6. **Raise defects.** Anything failing becomes `BUG-nnn` in the defects table and a ⬜ task in `docs/BACKLOG.md` for phase 8.

7. **Produce the Word version** `docs/6-testing/6-1_test-cases.docx` unless the user asked for markdown only, using the `docx` skill or `python-docx` in the project virtual environment.

8. **Write `docs/6-testing/6-2_test-run-report.md`** with the commands, the output summary and the coverage figure.

## Outputs

```
tests/e2e/*.spec.ts, playwright.config.ts
src/backend/tests/**, src/frontend/src/**/*.test.tsx
docs/6-testing/6-1_test-cases.md and .docx
docs/6-testing/6-2_test-run-report.md
docs/BACKLOG.md, docs/PROJECT_STATUS.md   (updated)
```

## Quality gate

- Every Slice 1 acceptance criterion maps to at least one `TC`.
- Unit tests pass. Playwright suite runs green locally.
- The e2e suite stays small, three to five specs, and finishes in under two minutes.
- Failures are logged as bugs rather than quietly ignored.

## Handover

Report pass and fail counts, coverage, the list of automated cases and any bug raised, then point to `/scp-phase7-security`.
