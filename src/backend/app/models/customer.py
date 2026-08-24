"""Customer (Scottish Power account holder) ORM model."""

from sqlmodel import Field, SQLModel


class Customer(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    account_number: str = Field(unique=True, index=True)
    email: str | None = None
    phone: str | None = None
