"""Customer lookup business logic (REQ-009)."""

from sqlmodel import Session, or_, select

from app.models.customer import Customer


def search_customers(session: Session, query: str | None) -> list[Customer]:
    statement = select(Customer)
    if query:
        like = f"%{query.strip()}%"
        statement = statement.where(
            or_(Customer.name.ilike(like), Customer.account_number.ilike(like))
        )
    return list(session.exec(statement.order_by(Customer.name)))


def get_customer(session: Session, customer_id: int) -> Customer | None:
    return session.get(Customer, customer_id)
