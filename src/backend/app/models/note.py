"""Note ORM model — a timestamped agent note on a ticket (REQ-008)."""

from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class Note(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    ticket_id: int = Field(foreign_key="ticket.id", index=True)
    agent_id: int = Field(foreign_key="agent.id")
    body: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
