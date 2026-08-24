"""Integration test for the Slice 1 end-to-end flow, phase 2 design
section 7 / phase 1 scope-and-slices.md: login -> dashboard list -> ticket
detail -> update status -> add note -> logout. Exercises the real login
endpoint (not the auth_headers fixture) and the real request/response
cycle through every layer, matching the demo script."""

from fastapi.testclient import TestClient
from sqlmodel import Session

from app.models.customer import Customer
from app.models.enums import TicketCategory, TicketStatus
from app.models.ticket import Ticket


def test_slice1_login_dashboard_detail_status_note_flow(
    client: TestClient, session: Session, customer: Customer, agent
):
    ticket = Ticket(
        customer_id=customer.id,
        subject="No power since this morning",
        description="Customer reports a full outage on their street.",
        category=TicketCategory.outage,
        status=TicketStatus.open,
    )
    session.add(ticket)
    session.commit()
    session.refresh(ticket)

    # 1. Login (US-001)
    login_response = client.post(
        "/api/v1/auth/login", json={"email": agent.email, "password": "agent1234"}
    )
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Dashboard list shows the ticket with correct status counts (US-002)
    list_response = client.get("/api/v1/tickets", headers=headers)
    assert list_response.status_code == 200
    list_body = list_response.json()
    assert any(item["id"] == ticket.id for item in list_body["items"])
    assert list_body["counts"]["open"] == 1

    # 3. Ticket detail shows customer info and an empty note history (US-003)
    detail_response = client.get(f"/api/v1/tickets/{ticket.id}", headers=headers)
    assert detail_response.status_code == 200
    detail_body = detail_response.json()
    assert detail_body["customer"]["account_number"] == customer.account_number
    assert detail_body["notes"] == []

    # 4. Update status to in_progress (US-004)
    status_response = client.patch(
        f"/api/v1/tickets/{ticket.id}/status", headers=headers, json={"status": "in_progress"}
    )
    assert status_response.status_code == 200
    assert status_response.json()["status"] == "in_progress"

    # 5. Add a note (US-005)
    note_response = client.post(
        f"/api/v1/tickets/{ticket.id}/notes",
        headers=headers,
        json={"body": "Confirmed outage with network operations, ETA 15:00."},
    )
    assert note_response.status_code == 201

    # 6. Re-fetch detail: status and note both reflect the changes, and the
    #    dashboard counts have moved accordingly.
    final_detail = client.get(f"/api/v1/tickets/{ticket.id}", headers=headers).json()
    assert final_detail["ticket"]["status"] == "in_progress"
    assert len(final_detail["notes"]) == 1
    assert final_detail["notes"][0]["agent_name"] == agent.name

    final_counts = client.get("/api/v1/tickets", headers=headers).json()["counts"]
    assert final_counts == {"open": 0, "in_progress": 1, "resolved": 0}

    # 7. Logout ends the flow cleanly.
    logout_response = client.post("/api/v1/auth/logout", headers=headers)
    assert logout_response.status_code == 200
