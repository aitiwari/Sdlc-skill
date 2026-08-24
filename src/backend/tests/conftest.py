"""Shared pytest fixtures: an isolated in-memory SQLite database per test
and a FastAPI TestClient wired to it."""

import os

# Set before importing app.* so Settings() picks these up. Keeps the app's
# own lifespan (which touches its own engine) from creating or seeding a
# real app.db file during tests; every route still uses the per-test
# session via the get_session override below.
os.environ.setdefault("DATABASE_URL", "sqlite://")
os.environ.setdefault("SEED_ON_STARTUP", "false")
os.environ.setdefault("JWT_SECRET", "test-secret")

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.core.security import hash_password
from app.db.session import get_session
from app.main import app
from app.models.agent import Agent
from app.models.customer import Customer


@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        return session

    app.dependency_overrides[get_session] = get_session_override
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()


@pytest.fixture(name="agent")
def agent_fixture(session: Session) -> Agent:
    agent = Agent(
        name="Test Agent",
        email="test.agent@scottishpower.example",
        password_hash=hash_password("agent1234"),
    )
    session.add(agent)
    session.commit()
    session.refresh(agent)
    return agent


@pytest.fixture(name="customer")
def customer_fixture(session: Session) -> Customer:
    customer = Customer(name="Margaret Wallace", account_number="SP-100234", email="m@example.com")
    session.add(customer)
    session.commit()
    session.refresh(customer)
    return customer


@pytest.fixture(name="auth_headers")
def auth_headers_fixture(client: TestClient, agent: Agent) -> dict[str, str]:
    response = client.post(
        "/api/v1/auth/login", json={"email": agent.email, "password": "agent1234"}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
