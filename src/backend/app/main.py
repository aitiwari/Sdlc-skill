"""App wiring only: create the FastAPI app, register middleware, CORS and
routers. No business logic here."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session

from app.core.config import get_settings
from app.core.logging import configure_logging, request_logging_middleware
from app.db.session import engine, init_db
from app.db.seed import seed_if_empty
from app.routers import auth, customers, health, notes, tickets

settings = get_settings()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    configure_logging()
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

API_PREFIX = "/api/v1"
app.include_router(health.router, prefix=API_PREFIX)
app.include_router(auth.router, prefix=API_PREFIX)
app.include_router(tickets.router, prefix=API_PREFIX)
app.include_router(notes.router, prefix=API_PREFIX)
app.include_router(customers.router, prefix=API_PREFIX)
