---
name: scp-phase8-bugfix-handover
description: Phase 8 of the SCP pipeline. Clears the open bug list, tidies the repository and writes the handover pack including the README, run book, environment variables and known limitations. Use this skill when the user says /scp-phase8-bugfix-handover, asks to fix remaining bugs, finish the project or prepare handover documentation, or when phase 7 is done and phase 8 is not.
---

# Phase 8: Bug fix and handover

## Preconditions

- Phase 7 ✅ DONE.

## Inputs

- `docs/BACKLOG.md` open bugs and deferred items
- `docs/6-testing/6-2_test-run-report.md`
- Template: `handover.md`

## Steps

1. **Triage the open list.** Every `BUG-nnn` and every deferred `CR-nnn` gets a severity and a decision: fix now, or move to the future work list with a reason. Anything blocking the demo flow is fixed now, whatever its label.

2. **Fix, test, record.** For each fix: root cause in one sentence, the change, the test added. Never fix a bug without adding the test that would have caught it.

3. **Run the full suite one more time** and record the result:
   ```bash
   cd src/backend && source .venv/bin/activate && pytest -q
   cd src/frontend && npm run test && npm run build
   npx playwright test
   ```

4. **Tidy the repository.** Remove scratch files, unused dependencies, commented out code and stale TODOs. Confirm `.gitignore` still covers everything generated. Confirm `.env` is absent and `.env.example` is complete.

5. **Write the root `README.md` properly**: what the project is, a screenshot or the demo script, the stack, the quick start for both halves, the test commands, the folder map and links into `docs/`.

6. **Write `docs/8-handover/8-1_handover.md`** from the template: what was built, run instructions, environment variables, project map, test commands, the bug fix log, known limitations and the prioritised next steps.

7. **Write `docs/8-handover/8-2_demo-script.md`**: the exact click by click path to demonstrate the product in five minutes, with the seed data needed.

8. **Reconcile the documents.** `PROJECT_STATUS.md`, `BACKLOG.md` and the phase documents must all agree. Fix any row that says ⬜ for work that is actually finished, and any ✅ for work that is not.

## Outputs

```
README.md                          (rewritten)
docs/8-handover/8-1_handover.md
docs/8-handover/8-2_demo-script.md
src/**                             (bug fixes with tests)
docs/BACKLOG.md, docs/PROJECT_STATUS.md   (reconciled)
```

## Quality gate

- No open high or medium bug.
- Full test suite green.
- A fresh clone can be run following the README alone, with no undocumented step.
- Every backlog row has an honest status.

## Handover

Report the bugs fixed, the final test numbers and the known limitations, then point to `/scp-phase9-github-push`.
