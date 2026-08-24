"""Regression test for CR-004: an unhandled exception from a service must
come back as the app's normal { "detail": ... } error shape with a 500,
not a bare framework error page, and must not crash the test client."""

from fastapi.testclient import TestClient

from app.deps import get_current_agent
from app.main import app
from app.models.agent import Agent


def test_unhandled_exception_returns_generic_500_json(agent: Agent):
    def broken_dependency() -> Agent:
        raise RuntimeError("simulated unexpected failure")

    app.dependency_overrides[get_current_agent] = broken_dependency
    try:
        with TestClient(app, raise_server_exceptions=False) as client:
            response = client.get("/api/v1/tickets")
    finally:
        del app.dependency_overrides[get_current_agent]

    assert response.status_code == 500
    assert response.json() == {"detail": "Internal server error"}
