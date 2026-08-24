"""App wiring only: create the FastAPI app, register middleware, CORS and
routers. No business logic here."""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlmodel import Session

from app.core.config import get_settings
from app.core.logging import configure_logging, logger, request_logging_middleware
from app.db.session import engine, init_db
from app.db.seed import seed_if_empty
from app.routers import auth, customers, health, notes, tickets

settings = get_settings()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    configure_logging()
    if settings.uses_default_jwt_secret:
        # A forgotten JWT_SECRET is a silent security hole: every token
        # would be forgeable with a secret published in this repo's source
        # (CR-001). Loud at startup rather than a note buried in docs.
        logger.error(
            "JWT_SECRET is unset -- using the insecure built-in default. "
            "Set JWT_SECRET in the environment before this is reachable "
            "outside local development."
        )
    init_db()
    if settings.seed_on_startup:
        with Session(engine) as session:
            seed_if_empty(session)
    yield


app = FastAPI(title="Scottish Power Customer Support Dashboard API", version="0.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.middleware("http")(request_logging_middleware)


@app.exception_handler(Exception)
async def unhandled_exception_handler(_request: Request, _exc: Exception) -> JSONResponse:
    """Turns any exception the routers/services didn't handle into the
    app's normal error shape instead of a bare framework error page
    (CR-004). The exception itself is logged by request_logging_middleware,
    which runs first and re-raises.
    """
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})

API_PREFIX = "/api/v1"
app.include_router(health.router, prefix=API_PREFIX)
app.include_router(auth.router, prefix=API_PREFIX)
app.include_router(tickets.router, prefix=API_PREFIX)
app.include_router(notes.router, prefix=API_PREFIX)
app.include_router(customers.router, prefix=API_PREFIX)
