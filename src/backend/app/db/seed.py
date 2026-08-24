"""Seeds demo data so a fresh clone has something to show immediately.
Idempotent: skips seeding if any agent already exists."""

from sqlmodel import Session, select

from app.core.security import hash_password
from app.models.agent import Agent
from app.models.customer import Customer
from app.models.enums import TicketCategory, TicketStatus
from app.models.note import Note
from app.models.ticket import Ticket

DEMO_AGENTS = [
    {"name": "Fiona Ross", "email": "fiona.ross@scottishpower.example", "password": "agent1234"},
    {"name": "Callum Bell", "email": "callum.bell@scottishpower.example", "password": "agent1234"},
]

DEMO_CUSTOMERS = [
    {"name": "Margaret Wallace", "account_number": "SP-100234", "email": "m.wallace@example.com", "phone": "07700 900123"},
    {"name": "James Ferguson", "account_number": "SP-100567", "email": "j.ferguson@example.com", "phone": "07700 900456"},
    {"name": "Aisha Khan", "account_number": "SP-100812", "email": "a.khan@example.com", "phone": "07700 900789"},
    {"name": "David Munro", "account_number": "SP-101045", "email": "d.munro@example.com", "phone": "07700 900321"},
]

DEMO_TICKETS = [
    {
        "customer": "SP-100234",
        "subject": "Direct debit charged twice this month",
        "description": "Customer reports two identical direct debit charges on 3rd and 5th of the month for the same billing period.",
        "category": TicketCategory.billing,
        "status": TicketStatus.open,
        "note": "Checked billing system, confirmed duplicate charge. Refund requested from finance team.",
    },
    {
        "customer": "SP-100567",
        "subject": "No power since this morning",
        "description": "Customer reports a full power outage affecting their street since approximately 07:30.",
        "category": TicketCategory.outage,
        "status": TicketStatus.in_progress,
        "note": "Confirmed with network operations: planned maintenance overran. ETA for restoration is 15:00.",
    },
    {
        "customer": "SP-100812",
        "subject": "Smart meter showing no readings",
        "description": "Customer's in-home display has shown no usage data for the past 5 days.",
        "category": TicketCategory.meter,
        "status": TicketStatus.open,
        "note": None,
    },
    {
        "customer": "SP-101045",
        "subject": "Question about switching to a fixed tariff",
        "description": "Customer wants to know the process and any exit fees for moving from variable to fixed tariff.",
        "category": TicketCategory.general,
        "status": TicketStatus.resolved,
        "note": "Explained tariff options and confirmed no exit fee applies. Customer will call back to confirm switch.",
    },
    {
        "customer": "SP-100234",
        "subject": "Meter reading dispute",
        "description": "Customer believes their last bill was based on an estimated reading that is too high.",
        "category": TicketCategory.meter,
        "status": TicketStatus.in_progress,
        "note": "Requested customer submit a photo of the current meter reading for manual correction.",
    },
]


def seed_if_empty(session: Session) -> None:
    existing = session.exec(select(Agent)).first()
    if existing is not None:
        return

    agents = []
    for data in DEMO_AGENTS:
        agent = Agent(name=data["name"], email=data["email"], password_hash=hash_password(data["password"]))
        session.add(agent)
        agents.append(agent)
    session.commit()
    for agent in agents:
        session.refresh(agent)

    customers_by_account = {}
    for data in DEMO_CUSTOMERS:
        customer = Customer(**data)
        session.add(customer)
        customers_by_account[data["account_number"]] = customer
    session.commit()
    for customer in customers_by_account.values():
        session.refresh(customer)

    for i, data in enumerate(DEMO_TICKETS):
        customer = customers_by_account[data["customer"]]
        ticket = Ticket(
            customer_id=customer.id,
            subject=data["subject"],
            description=data["description"],
            category=data["category"],
            status=data["status"],
            assigned_agent_id=agents[i % len(agents)].id,
        )
        session.add(ticket)
        session.commit()
        session.refresh(ticket)

        if data["note"]:
            session.add(Note(ticket_id=ticket.id, agent_id=agents[i % len(agents)].id, body=data["note"]))
            session.commit()
