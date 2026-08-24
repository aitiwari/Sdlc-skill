"""Request/response shapes for tickets (REQ-002 through REQ-010, REQ-012)."""

from datetime import datetime

from pydantic import BaseModel, Field

from app.models.enums import TicketCategory, TicketStatus
from app.schemas.customer import CustomerOut
from app.schemas.note import NoteOut


class TicketCreate(BaseModel):
    customer_id: int
    subject: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1, max_length=4000)
    category: TicketCategory


class StatusUpdate(BaseModel):
    status: TicketStatus


class CategoryUpdate(BaseModel):
    category: TicketCategory


class TicketOut(BaseModel):
    id: int
    customer_id: int
    customer_name: str
    subject: str
    description: str
    category: TicketCategory
    status: TicketStatus
    created_at: datetime
    updated_at: datetime


class StatusCounts(BaseModel):
    open: int = 0
    in_progress: int = 0
    resolved: int = 0


class TicketListResponse(BaseModel):
    items: list[TicketOut]
    counts: StatusCounts


class TicketDetailOut(BaseModel):
    ticket: TicketOut
    customer: CustomerOut
    notes: list[NoteOut]
