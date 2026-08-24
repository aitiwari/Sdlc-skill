---
name: scp-phase7-security
description: Phase 7 of the SCP pipeline. Runs a practical OWASP style security pass over the application, checks dependencies, fixes high and medium issues and writes a security report. Use this skill when the user says /scp-phase7-security, asks for a security review, OWASP check or dependency audit, or when phase 6 is done and phase 7 is not.
---

# Phase 7: Security testing

A practical hardening pass, not a penetration test. Fix what matters, log the rest.

## Preconditions

- Phase 6 ✅ DONE, tests green.

## Inputs

- All files under `src/`
- `docs/2-design/2-1_design-document.md` security section
- Template: `security-report.md`

## Steps

1. **Work the checklist** in the template, one row at a time, recording evidence such as the file and line or the command output. Cover input validation, injection, authentication, authorisation, secret handling, transport, CORS, security headers, error leakage, rate limiting, dependency health and logging hygiene.

2. **If the project uses an LLM**, add these checks:
   - User input is never concatenated blindly into a system prompt.
   - Model output is never executed, rendered as raw HTML, or used directly in a query.
   - Prompt and response logging excludes personal data.
   - A token or cost ceiling exists per request.

3. **Run the dependency audits.**
   ```bash
   cd src/backend && source .venv/bin/activate && pip install pip-audit && pip-audit
   cd src/frontend && npm audit --omit=dev
   ```
   Upgrade anything with a high advisory. Record what changed.

4. **Try a few adversarial requests** against the running API: missing auth header, another user's record ID, oversized payload, malformed JSON, SQL like strings in text fields, path traversal in any file parameter. Record what the API actually returned.

5. **Fix high and medium findings now.** Common ones: missing ownership check on a detail endpoint, stack trace returned on a 500, `CORS: *`, no rate limit on login, secret committed in a config file, password hashing missing.

6. **Add a regression test** for each fixed security finding, so it cannot come back.

7. **Write `docs/7-security/7-1_security-report.md`** from the template with the checklist results, findings table, commands run and the residual risk statement.

## Outputs

```
docs/7-security/7-1_security-report.md
src/**                                   (fixes and regression tests)
docs/BACKLOG.md, docs/PROJECT_STATUS.md  (updated)
```

## Quality gate

- No secret exists anywhere in the repository. Confirm with a grep for common key patterns.
- Zero open high or medium security findings.
- Every checklist row has a result and evidence, not a blank.
- Tests still pass after the fixes.

## Handover

Report the checklist score, the findings fixed and the residual risk, then point to `/scp-phase8-bugfix-handover`.
