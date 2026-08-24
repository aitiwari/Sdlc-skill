"""Tests for US-001: agent login and logout."""

from fastapi.testclient import TestClient

from app.core.security import create_access_token
from app.models.agent import Agent


def test_login_success(client: TestClient, agent: Agent):
    response = client.post(
        "/api/v1/auth/login", json={"email": agent.email, "password": "agent1234"}
    )
    assert response.status_code == 200
    body = response.json()
    assert body["access_token"]
    assert body["agent"]["email"] == agent.email


def test_login_failure_wrong_password(client: TestClient, agent: Agent):
    response = client.post(
        "/api/v1/auth/login", json={"email": agent.email, "password": "wrong-password"}
    )
    assert response.status_code == 401


def test_login_failure_unknown_email(client: TestClient):
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "nobody@scottishpower.example", "password": "whatever"},
    )
    assert response.status_code == 401


def test_logout_requires_auth(client: TestClient):
    response = client.post("/api/v1/auth/logout")
    assert response.status_code == 401


def test_logout_success(client: TestClient, auth_headers: dict[str, str]):
    response = client.post("/api/v1/auth/logout", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_token_with_non_numeric_subject_is_rejected_not_500(client: TestClient):
    # Regression test for CR-002: a validly-signed token whose subject
    # isn't an integer agent id previously crashed get_current_agent with
    # an unhandled ValueError (int("not-an-id")), returning a bare 500
    # instead of a clean 401.
    token = create_access_token(subject="not-an-id")
    response = client.get("/api/v1/tickets", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401


def test_garbage_bearer_token_is_rejected(client: TestClient):
    response = client.get(
        "/api/v1/tickets", headers={"Authorization": "Bearer this-is-not-a-jwt"}
    )
    assert response.status_code == 401


def test_token_for_deleted_agent_is_rejected(client: TestClient, agent: Agent):
    # A token can be validly signed and structurally fine but reference an
    # agent id that no longer exists (e.g. the account was removed after
    # the token was issued).
    token = create_access_token(subject=str(agent.id + 999))
    response = client.get("/api/v1/tickets", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401
