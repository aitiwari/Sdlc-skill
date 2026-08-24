# CODE REVIEW REPORT

Project      : Scottish Power Customer Support Dashboard
Phase        : 5
Reviewed on  : 2026-08-24
Scope        : All files under `src/backend/app/**` and `src/frontend/src/**` written in phases 3-4 (commits `d677a20`, `2775f8e`)

## 1. Summary

| Severity | Found | Fixed | Deferred |
|---|---|---|---|
| High | 0 | 0 | 0 |
| Medium | 5 | 5 | 0 |
| Low | 2 | 0 | 2 |

Policy: fix all high and medium findings. Log low findings without fixing them.

## 2. Findings

| ID | Severity | Category | File and line | Finding | Action |
|---|---|---|---|---|---|
| CR-001 | Medium | Security | `app/core/config.py`, `app/main.py` | `JWT_SECRET` defaults to a hardcoded, publicly-visible string with no signal if an operator forgets to override it -- every issued token would be forgeable by anyone who reads this repo | Fixed |
| CR-002 | Medium | Error handling | `app/deps.py:29` (pre-fix) | A validly-signed JWT whose `sub` claim isn't an integer crashed `get_current_agent` with an unhandled `ValueError` from `int(subject)`, returning a bare 500 instead of a 401 | Fixed |
| CR-003 | Medium | Performance | `app/services/ticket_service.py` (`list_tickets`) | Dashboard status counts (REQ-012) were computed by loading every ticket row into Python and tallying them there, instead of a single SQL aggregate -- within this build's NFR-001 budget (≤200 tickets) but an unbounded full-table read that degrades linearly with ticket volume | Fixed |
| CR-004 | Medium | Error handling | `app/core/logging.py`, `app/main.py` | An unhandled exception from any route bypassed the structured request-logging middleware entirely (it propagated past `call_next` before the log line ran) and returned the framework's bare default error page, leaving no log trace and a response shape inconsistent with the rest of the API | Fixed |
| CR-005 | Medium | Testability | `src/backend/tests/` (gap) | `app/core/security.py` -- password hashing and JWT creation/decoding, the security-critical core of authentication -- had zero direct unit tests, only indirect coverage through the two auth routes (no coverage at all for expired-token or wrong-signature decoding) | Fixed |
| CR-006 | Low | Maintainability | `src/frontend/src/pages/DashboardPage.tsx`, `CustomerLookupPage.tsx`, `NewTicketPage.tsx` | The same 300ms debounce pattern (`useState` + `useEffect` + `setTimeout`) is duplicated across three screens instead of a shared `useDebouncedValue` hook | Deferred |
| CR-007 | Low | Security | `app/routers/auth.py` (`POST /auth/login`) | No rate limiting or lockout on repeated failed login attempts -- acceptable for this internal minimal-scope demo build, but should be added before any real deployment with real credentials | Deferred |

Categories: Security, Correctness, Performance, Maintainability, Error handling, Testability, Style.

## 3. Showcase fix 1: CR-004 (unhandled exceptions were invisible and inconsistent)

**Problem**

`request_logging_middleware` called `await call_next(request)` and only
logged *after* it returned. If a route or service raised an exception that
nothing downstream caught, that exception propagated straight past the
`response = await call_next(request)` line -- the structured "request
handled" log line never executed, and there was no exception handler
registered on the `FastAPI` app, so Starlette's bare default error page was
returned instead of this API's `{ "detail": "..." }` error shape. In
practice this meant any genuine bug in a service function would be
invisible in the logs and would break the frontend's error handling (which
reads `detail` from every non-2xx response).

**Before**

```python
async def request_logging_middleware(request, call_next):
    request_id = str(uuid.uuid4())
    start = time.perf_counter()
    response = await call_next(request)  # exception here skips everything below
    duration_ms = round((time.perf_counter() - start) * 1000, 2)
    response.headers["X-Request-ID"] = request_id
    logger.info("request handled", extra={...})
    return response
```

No `@app.exception_handler` was registered anywhere in `app/main.py`.

**After**

```python
async def request_logging_middleware(request, call_next):
    request_id = str(uuid.uuid4())
    start = time.perf_counter()

    try:
        response = await call_next(request)
    except Exception:
        duration_ms = round((time.perf_counter() - start) * 1000, 2)
        logger.error(
            "request failed with an unhandled exception",
            exc_info=True,
            extra={"request_id": request_id, "method": request.method,
                   "path": request.url.path, "status_code": 500,
                   "duration_ms": duration_ms},
        )
        raise
    ...
```

```python
@app.exception_handler(Exception)
async def unhandled_exception_handler(_request: Request, _exc: Exception) -> JSONResponse:
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})
```

`JsonFormatter.format` was also updated to include `record.exc_info` (via
`self.formatException`) when present, so the ERROR log line actually
carries the traceback instead of just the summary message.

**Why this fix**

Every unhandled exception now produces exactly one structured ERROR log
line with a traceback and request id, and the client always gets the same
`{ "detail": "..." }` shape the frontend already expects for every other
error. `tests/test_error_handling.py::test_unhandled_exception_returns_generic_500_json`
forces a dependency to raise `RuntimeError` and asserts the response is
`500` with `{"detail": "Internal server error"}`, proving the handler
works without needing a real bug to trigger it.

## 4. Showcase fix 2: CR-001 (silent insecure default JWT secret)

**Problem**

`Settings.jwt_secret` defaulted to the literal string `"dev-secret-change-me"`,
committed in this repo's own source. If `JWT_SECRET` is never set in the
environment -- an easy mistake, since the app runs perfectly well without
it locally -- every JWT the app issues is signed with a secret anyone with
read access to this repository already knows, meaning any of them could
forge a valid agent session token. Nothing in the app signalled that this
had happened.

**Before**

```python
class Settings(BaseSettings):
    ...
    jwt_secret: str = "dev-secret-change-me"
```

No check anywhere for whether this default was still in effect.

**After**

```python
DEFAULT_JWT_SECRET = "dev-secret-change-me"

class Settings(BaseSettings):
    ...
    jwt_secret: str = DEFAULT_JWT_SECRET

    @property
    def uses_default_jwt_secret(self) -> bool:
        return self.jwt_secret == DEFAULT_JWT_SECRET
```

```python
@asynccontextmanager
async def lifespan(_app: FastAPI):
    configure_logging()
    if settings.uses_default_jwt_secret:
        logger.error(
            "JWT_SECRET is unset -- using the insecure built-in default. "
            "Set JWT_SECRET in the environment before this is reachable "
            "outside local development."
        )
    ...
```

**Why this fix**

Local development still works with zero configuration (the point of a
sensible default), but the moment the app starts with that default still
in place, an unmissable ERROR-level structured log line says so, naming
exactly what to fix. This is the cheapest possible mitigation that doesn't
break the "one command to start" NFR (NFR-005) -- refusing to start
without a real secret was considered and rejected, since it would also
block the documented local-dev quick start in
`docs/3-backend/3-1_backend-notes.md`. No existing test could prove a log
line was emitted without over-testing logging infrastructure, so this fix
was verified manually (see the phase 5 commit) by starting the server with
no `JWT_SECRET` set and confirming the structured warning appears exactly
once at startup.

## 5. Deferred items

| ID | Reason for deferring | Suggested phase |
|---|---|---|
| CR-006 | Minor duplication (three ~10-line debounce blocks), no functional impact, low value relative to the risk of touching three working screens for a refactor-only change | Backlog (`TASK-034`, tech-debt) |
| CR-007 | Out of scope for this build's minimal internal demo purpose (single agent role, no real user directory, no live deployment per ADR-001); a real deployment should add this before going live | Backlog (`TASK-035`, tech-debt) |
