"""Tests for US-005: add a note to a ticket."""

from fastapi.testclient import TestClient
from sqlmodel import Session

from app.models.customer import Customer
from app.models.enums import TicketCategory, TicketStatus
from app.models.ticket import Ticket


def make_ticket(session: Session, customer: Customer) -> Ticket:
    ticket = Ticket(
        customer_id=customer.id,
        subject="Test subject",
        description="Test description",
        category=TicketCategory.billing,
        status=TicketStatus.open,
    )
    session.add(ticket)
    session.commit()
    session.refresh(ticket)
    return ticket


def test_add_note_success(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    ticket = make_ticket(session, customer)

    response = client.post(
        f"/api/v1/tickets/{ticket.id}/notes",
        headers=auth_headers,
        json={"body": "Called customer back, issue resolved."},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["body"] == "Called customer back, issue resolved."
    assert body["agent_name"]

    detail = client.get(f"/api/v1/tickets/{ticket.id}", headers=auth_headers).json()
    assert len(detail["notes"]) == 1


def test_add_note_empty_body_rejected(
    client: TestClient, auth_headers: dict[str, str], session: Session, customer: Customer
):
    ticket = make_ticket(session, customer)

    response = client.post(
        f"/api/v1/tickets/{ticket.id}/notes", headers=auth_headers, json={"body": ""}
    )
    assert response.status_code == 422


def test_add_note_ticket_not_found(client: TestClient, auth_headers: dict[str, str]):
    response = client.post(
        "/api/v1/tickets/999/notes", headers=auth_headers, json={"body": "hello"}
    )
    assert response.status_code == 404
