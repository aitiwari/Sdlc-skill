"""Tests for US-010: customer lookup."""

from fastapi.testclient import TestClient

from app.models.customer import Customer


def test_lookup_by_account_number(
    client: TestClient, auth_headers: dict[str, str], customer: Customer
):
    response = client.get("/api/v1/customers?q=SP-100234", headers=auth_headers)
    assert response.status_code == 200
    items = response.json()["items"]
    assert len(items) == 1
    assert items[0]["name"] == "Margaret Wallace"


def test_lookup_by_partial_name(
    client: TestClient, auth_headers: dict[str, str], customer: Customer
):
    response = client.get("/api/v1/customers?q=Wall", headers=auth_headers)
    assert len(response.json()["items"]) == 1


def test_lookup_no_match(client: TestClient, auth_headers: dict[str, str], customer: Customer):
    response = client.get("/api/v1/customers?q=NoSuchCustomer", headers=auth_headers)
    assert response.json()["items"] == []


def test_lookup_requires_auth(client: TestClient):
    response = client.get("/api/v1/customers?q=Wallace")
    assert response.status_code == 401
