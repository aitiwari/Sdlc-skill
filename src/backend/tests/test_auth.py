"""Tests for US-001: agent login and logout."""

from fastapi.testclient import TestClient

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
