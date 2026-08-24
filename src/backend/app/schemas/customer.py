"""Request/response shapes for customer lookup (REQ-009)."""

from pydantic import BaseModel


class CustomerOut(BaseModel):
    id: int
    name: str
    account_number: str
    email: str | None = None
    phone: str | None = None


class CustomerListResponse(BaseModel):
    items: list[CustomerOut]
