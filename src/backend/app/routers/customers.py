"""Customer lookup route (REQ-009)."""

from fastapi import APIRouter

from app.deps import CurrentAgentDep, SessionDep
from app.schemas.customer import CustomerListResponse, CustomerOut
from app.services.customer_service import search_customers

router = APIRouter(prefix="/customers", tags=["customers"])


@router.get("", response_model=CustomerListResponse)
def list_customers(
    session: SessionDep, _agent: CurrentAgentDep, q: str | None = None
) -> CustomerListResponse:
    customers = search_customers(session, q)
    return CustomerListResponse(
        items=[
            CustomerOut(
                id=c.id, name=c.name, account_number=c.account_number, email=c.email, phone=c.phone
            )
            for c in customers
        ]
    )
