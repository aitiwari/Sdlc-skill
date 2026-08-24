"""Tests for the startup seed script (app/db/seed.py)."""

from sqlmodel import select

from app.db.seed import seed_if_empty
from app.models.agent import Agent
from app.models.customer import Customer
from app.models.note import Note
from app.models.ticket import Ticket


def test_seed_if_empty_creates_demo_data(session):
    seed_if_empty(session)

    agents = session.exec(select(Agent)).all()
    customers = session.exec(select(Customer)).all()
    tickets = session.exec(select(Ticket)).all()
    notes = session.exec(select(Note)).all()

    assert len(agents) == 2
    assert len(customers) == 4
    assert len(tickets) == 5
    assert len(notes) >= 1

    # Every ticket must reference a customer and (where assigned) an agent
    # that actually exist -- catches an off-by-one in the seed's index
    # lookups.
    customer_ids = {c.id for c in customers}
    agent_ids = {a.id for a in agents}
    for ticket in tickets:
        assert ticket.customer_id in customer_ids
        if ticket.assigned_agent_id is not None:
            assert ticket.assigned_agent_id in agent_ids


def test_seed_if_empty_is_idempotent(session):
    seed_if_empty(session)
    first_agent_count = len(session.exec(select(Agent)).all())

    seed_if_empty(session)
    second_agent_count = len(session.exec(select(Agent)).all())

    assert first_agent_count == second_agent_count == 2
