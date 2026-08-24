"""Tests for US-002..US-004, US-006..US-009: ticket list, detail, status,
category, filter, search and creation."""

from fastapi.testclient import TestClient
from sqlmodel import Session

from app.models.customer import Customer
from app.models.enums import TicketCategory, TicketStatus
from app.models.ticket import Ticket


def make_ticket(session: Session, customer: Customer, **overrides) -> Ticket:
    defaults = dict(
        customer_id=customer.id,
        subject="Test subject",
        description="Test description",
        category=TicketCategory.billing,
        status=TicketStatus.open,
    )
    defaults.update(overrides)
    ticket = Ticket(**defaults)
    session.add(ticket)
    session.commit()
    session.refresh(ticket)
    return ticket


def test_list_tickets_empty(client: TestClient, auth_headers: dict[str, str]):
    response = client.get("/api/v1/tickets", headers=auth_headers)
    assert response.status_code == 200
    body = response.json()
    assert body["items"] == []
    assert body["counts"] == {"open": 0, "in_progress": 0, "resolved": 0}


def test_list_tickets_requires_auth(client: TestClient):
    response = client.get("/api/v1/tickets")
    assert response.status_code == 401


def test_list_tickets_returns_customer_and_counts(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    make_ticket(session, customer, status=TicketStatus.open)
    make_ticket(session, customer, status=TicketStatus.resolved)

    response = client.get("/api/v1/tickets", headers=auth_headers)
    body = response.json()
    assert len(body["items"]) == 2
    assert body["items"][0]["customer_name"] == "Margaret Wallace"
    assert body["counts"] == {"open": 1, "in_progress": 0, "resolved": 1}


def test_filter_tickets_by_status(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    make_ticket(session, customer, status=TicketStatus.open)
    make_ticket(session, customer, status=TicketStatus.resolved)

    response = client.get("/api/v1/tickets?status_filter=open", headers=auth_headers)
    body = response.json()
    assert len(body["items"]) == 1
    assert body["items"][0]["status"] == "open"


def test_search_tickets_by_customer_name(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    make_ticket(session, customer)

    response = client.get("/api/v1/tickets?q=Wallace", headers=auth_headers)
    assert len(response.json()["items"]) == 1

    response = client.get("/api/v1/tickets?q=Nobody", headers=auth_headers)
    assert response.json()["items"] == []


def test_search_tickets_by_numeric_ticket_id(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    target = make_ticket(session, customer, subject="Target ticket")
    make_ticket(session, customer, subject="Other ticket")

    response = client.get(f"/api/v1/tickets?q={target.id}", headers=auth_headers)
    items = response.json()["items"]
    assert len(items) == 1
    assert items[0]["id"] == target.id


def test_get_ticket_detail(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    ticket = make_ticket(session, customer)

    response = client.get(f"/api/v1/tickets/{ticket.id}", headers=auth_headers)
    assert response.status_code == 200
    body = response.json()
    assert body["ticket"]["id"] == ticket.id
    assert body["customer"]["account_number"] == "SP-100234"
    assert body["notes"] == []


def test_get_ticket_detail_not_found(client: TestClient, auth_headers: dict[str, str]):
    response = client.get("/api/v1/tickets/999", headers=auth_headers)
    assert response.status_code == 404


def test_create_ticket(client: TestClient, auth_headers: dict[str, str], customer: Customer):
    response = client.post(
        "/api/v1/tickets",
        headers=auth_headers,
        json={
            "customer_id": customer.id,
            "subject": "Power cut",
            "description": "No power since 6am",
            "category": "outage",
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body["status"] == "open"
    assert body["category"] == "outage"


def test_create_ticket_missing_fields_rejected(client: TestClient, auth_headers: dict[str, str]):
    response = client.post("/api/v1/tickets", headers=auth_headers, json={"subject": "x"})
    assert response.status_code == 422


def test_create_ticket_unknown_customer_rejected(client: TestClient, auth_headers: dict[str, str]):
    response = client.post(
        "/api/v1/tickets",
        headers=auth_headers,
        json={
            "customer_id": 999,
            "subject": "x",
            "description": "y",
            "category": "billing",
        },
    )
    assert response.status_code == 404


def test_update_status_valid(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    ticket = make_ticket(session, customer, status=TicketStatus.open)

    response = client.patch(
        f"/api/v1/tickets/{ticket.id}/status", headers=auth_headers, json={"status": "resolved"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "resolved"


def test_update_status_ticket_not_found(client: TestClient, auth_headers: dict[str, str]):
    response = client.patch(
        "/api/v1/tickets/999/status", headers=auth_headers, json={"status": "resolved"}
    )
    assert response.status_code == 404


def test_update_status_invalid_value_rejected(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    ticket = make_ticket(session, customer)

    response = client.patch(
        f"/api/v1/tickets/{ticket.id}/status", headers=auth_headers, json={"status": "cancelled"}
    )
    assert response.status_code == 422


def test_update_category_valid(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    ticket = make_ticket(session, customer, category=TicketCategory.general)

    response = client.patch(
        f"/api/v1/tickets/{ticket.id}/category", headers=auth_headers, json={"category": "meter"}
    )
    assert response.status_code == 200
    assert response.json()["category"] == "meter"


def test_update_category_ticket_not_found(client: TestClient, auth_headers: dict[str, str]):
    response = client.patch(
        "/api/v1/tickets/999/category", headers=auth_headers, json={"category": "billing"}
    )
    assert response.status_code == 404


def test_update_category_invalid_value_rejected(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    ticket = make_ticket(session, customer)

    response = client.patch(
        f"/api/v1/tickets/{ticket.id}/category", headers=auth_headers, json={"category": "unknown"}
    )
    assert response.status_code == 422
