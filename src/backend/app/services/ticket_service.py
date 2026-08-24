"""Ticket business logic: list/filter/search, create, detail, status,
category and notes (REQ-002 through REQ-010, REQ-012)."""

from datetime import datetime, timezone

from sqlmodel import Session, func, or_, select

from app.models.agent import Agent
from app.models.customer import Customer
from app.models.enums import TicketCategory, TicketStatus
from app.models.note import Note
from app.models.ticket import Ticket
from app.schemas.customer import CustomerOut
from app.schemas.note import NoteOut
from app.schemas.ticket import (
    StatusCounts,
    TicketCreate,
    TicketDetailOut,
    TicketListResponse,
    TicketOut,
)


class CustomerNotFoundError(Exception):
    """Raised when a ticket references a customer that does not exist."""


class TicketNotFoundError(Exception):
    """Raised when a ticket id does not match any row."""


def _to_ticket_out(ticket: Ticket, customer_name: str) -> TicketOut:
    return TicketOut(
        id=ticket.id,
        customer_id=ticket.customer_id,
        customer_name=customer_name,
        subject=ticket.subject,
        description=ticket.description,
        category=ticket.category,
        status=ticket.status,
        created_at=ticket.created_at,
        updated_at=ticket.updated_at,
    )


def list_tickets(
    session: Session, status_filter: TicketStatus | None, query: str | None
) -> TicketListResponse:
    statement = select(Ticket, Customer).join(Customer, Ticket.customer_id == Customer.id)

    if status_filter is not None:
        statement = statement.where(Ticket.status == status_filter)

    if query:
        like = f"%{query.strip()}%"
        conditions = [Customer.name.ilike(like)]
        if query.strip().isdigit():
            conditions.append(Ticket.id == int(query.strip()))
        statement = statement.where(or_(*conditions))

    rows = session.exec(statement.order_by(Ticket.updated_at.desc()))
    items = [_to_ticket_out(ticket, customer.name) for ticket, customer in rows]

    # Counts reflect the full ticket set, not the current filter, so the
    # dashboard summary (REQ-012) always shows the true totals. Computed as
    # a single GROUP BY aggregate rather than loading every ticket row into
    # Python to tally them -- the previous version worked within this
    # project's NFR-001 budget (<=200 seeded tickets) but was an unbounded
    # full-table read that would degrade linearly with ticket volume
    # (CR-003).
    count_rows = session.exec(
        select(Ticket.status, func.count()).group_by(Ticket.status)
    ).all()
    counts = StatusCounts()
    for ticket_status, count in count_rows:
        setattr(counts, ticket_status.value, count)

    return TicketListResponse(items=items, counts=counts)


def create_ticket(session: Session, payload: TicketCreate) -> TicketOut:
    customer = session.get(Customer, payload.customer_id)
    if customer is None:
        raise CustomerNotFoundError(f"Customer {payload.customer_id} does not exist")

    ticket = Ticket(
        customer_id=payload.customer_id,
        subject=payload.subject,
        description=payload.description,
        category=payload.category,
        status=TicketStatus.open,
    )
    session.add(ticket)
    session.commit()
    session.refresh(ticket)
    return _to_ticket_out(ticket, customer.name)


def get_ticket_detail(session: Session, ticket_id: int) -> TicketDetailOut:
    ticket = session.get(Ticket, ticket_id)
    if ticket is None:
        raise TicketNotFoundError(f"Ticket {ticket_id} not found")

    customer = session.get(Customer, ticket.customer_id)
    notes_statement = (
        select(Note, Agent)
        .join(Agent, Note.agent_id == Agent.id)
        .where(Note.ticket_id == ticket_id)
        .order_by(Note.created_at.desc())
    )
    notes = [
        NoteOut(
            id=note.id,
            ticket_id=note.ticket_id,
            agent_id=note.agent_id,
            agent_name=agent.name,
            body=note.body,
            created_at=note.created_at,
        )
        for note, agent in session.exec(notes_statement)
    ]

    return TicketDetailOut(
        ticket=_to_ticket_out(ticket, customer.name),
        customer=CustomerOut(
            id=customer.id,
            name=customer.name,
            account_number=customer.account_number,
            email=customer.email,
            phone=customer.phone,
        ),
        notes=notes,
    )


def update_status(session: Session, ticket_id: int, new_status: TicketStatus) -> TicketOut:
    ticket = session.get(Ticket, ticket_id)
    if ticket is None:
        raise TicketNotFoundError(f"Ticket {ticket_id} not found")

    ticket.status = new_status
    ticket.updated_at = datetime.now(timezone.utc)
    session.add(ticket)
    session.commit()
    session.refresh(ticket)

    customer = session.get(Customer, ticket.customer_id)
    return _to_ticket_out(ticket, customer.name)


def update_category(session: Session, ticket_id: int, new_category: TicketCategory) -> TicketOut:
    ticket = session.get(Ticket, ticket_id)
    if ticket is None:
        raise TicketNotFoundError(f"Ticket {ticket_id} not found")

    ticket.category = new_category
    ticket.updated_at = datetime.now(timezone.utc)
    session.add(ticket)
    session.commit()
    session.refresh(ticket)

    customer = session.get(Customer, ticket.customer_id)
    return _to_ticket_out(ticket, customer.name)


def add_note(session: Session, ticket_id: int, agent: Agent, body: str) -> NoteOut:
    ticket = session.get(Ticket, ticket_id)
    if ticket is None:
        raise TicketNotFoundError(f"Ticket {ticket_id} not found")

    note = Note(ticket_id=ticket_id, agent_id=agent.id, body=body)
    session.add(note)

    ticket.updated_at = datetime.now(timezone.utc)
    session.add(ticket)

    session.commit()
    session.refresh(note)

    return NoteOut(
        id=note.id,
        ticket_id=note.ticket_id,
        agent_id=note.agent_id,
        agent_name=agent.name,
        body=note.body,
        created_at=note.created_at,
    )
