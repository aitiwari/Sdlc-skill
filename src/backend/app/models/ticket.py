"""Ticket ORM model — the core entity of the dashboard."""

from datetime import datetime, timezone

from sqlmodel import Field, SQLModel

from app.models.enums import TicketCategory, TicketStatus


class Ticket(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    customer_id: int = Field(foreign_key="customer.id", index=True)
    assigned_agent_id: int | None = Field(default=None, foreign_key="agent.id")
    subject: str
    description: str
    category: TicketCategory
    status: TicketStatus = Field(default=TicketStatus.open, index=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
