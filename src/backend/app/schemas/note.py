"""Request/response shapes for ticket notes (REQ-008)."""

from datetime import datetime

from pydantic import BaseModel, Field


class NoteCreate(BaseModel):
    body: str = Field(min_length=1, max_length=4000)


class NoteOut(BaseModel):
    id: int
    ticket_id: int
    agent_id: int
    agent_name: str
    body: str
    created_at: datetime
