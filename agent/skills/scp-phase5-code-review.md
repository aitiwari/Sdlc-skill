---
name: scp-phase5-code-review
description: Phase 5 of the SCP pipeline. Reviews the backend and frontend code written in phases 3 and 4, fixes only the high and medium severity findings, documents one or two of them fully as showcase examples and writes a review report. Use this skill when the user says /scp-phase5-code-review, asks for a code review or quality pass, or when phase 4 is done and phase 5 is not.
---

# Phase 5: Code review

## Preconditions

- Phase 3 and 4 ✅ DONE, both halves run.

## Inputs

- All files under `src/`
- `agent/shared/developer-guidelines.md` (the review checklist)
- Template: `code-review-report.md`

## Severity policy

| Severity | Meaning | Action |
|---|---|---|
| High | Security hole, data loss, broken core flow, unhandled crash path | Fix now |
| Medium | Wrong error handling, missing validation, N plus 1 query, leaky abstraction, missing test on a core service | Fix now |
| Low | Naming, formatting, minor duplication, cosmetic | Log only, do not fix |

## Steps

1. **Review systematically**, not by skimming. Walk these passes in order:
   1. Security: input validation, injection risk, secret handling, auth checks, CORS, error leakage.
   2. Correctness: edge cases, null and empty handling, status codes, race conditions, transaction boundaries.
   3. Error handling: what happens when the database, the network or the LLM fails.
   4. Performance: queries in loops, missing pagination, unnecessary re-renders, unbounded payloads.
   5. Maintainability: layering violations, files over roughly 300 lines, duplicated logic, dead code.
   6. Testability and coverage gaps on core services.

2. **Log every finding** as `CR-nnn` with severity, category, file and line, and a one sentence description.

3. **Fix all high and medium findings.** After each fix, run the relevant tests. If a fix changes behaviour, add or update the unit test that proves it.

4. **Write up one or two findings as showcase fixes** in full: the problem, the before code, the after code, why the fix is right and the test that now covers it. Pick the most instructive ones, ideally one security or correctness issue and one design issue.

5. **Write `docs/5-code-review/5-1_code-review-report.md`** from the template with the summary counts, the full findings table, the showcase sections and the deferred low items.

6. **Push deferred low findings into `docs/BACKLOG.md`** as ⬜ tasks tagged `tech-debt`, so nothing quietly disappears.

## Outputs

```
docs/5-code-review/5-1_code-review-report.md
src/**                                   (fixes applied)
docs/BACKLOG.md, docs/PROJECT_STATUS.md  (updated)
```

## Quality gate

- Zero open high findings, zero open medium findings.
- All tests still pass after the fixes.
- At least one showcase fix is documented with before and after code.
- Low findings are logged, not silently dropped.

## Handover

Report the counts by severity, name the fixes made, then point to `/scp-phase6-testing`.
