"""Ticket routes: list/filter/search, create, detail, status and category
updates (REQ-002 through REQ-007, REQ-010, REQ-012)."""

from fastapi import APIRouter, HTTPException, status

from app.deps import CurrentAgentDep, SessionDep
from app.models.enums import TicketStatus
from app.schemas.ticket import (
    CategoryUpdate,
    StatusUpdate,
    TicketCreate,
    TicketDetailOut,
    TicketListResponse,
    TicketOut,
)
from app.services.ticket_service import (
    CustomerNotFoundError,
    TicketNotFoundError,
    create_ticket,
    get_ticket_detail,
    list_tickets,
    update_category,
    update_status,
)

router = APIRouter(prefix="/tickets", tags=["tickets"])


@router.get("", response_model=TicketListResponse)
def get_tickets(
    session: SessionDep,
    _agent: CurrentAgentDep,
    status_filter: TicketStatus | None = None,
    q: str | None = None,
) -> TicketListResponse:
    return list_tickets(session, status_filter, q)


@router.post("", response_model=TicketOut, status_code=status.HTTP_201_CREATED)
def post_ticket(payload: TicketCreate, session: SessionDep, _agent: CurrentAgentDep) -> TicketOut:
    try:
        return create_ticket(session, payload)
    except CustomerNotFoundError as exc:
        raise HTTPException(status.HTTP_404_NOT_FOUND, str(exc)) from exc


@router.get("/{ticket_id}", response_model=TicketDetailOut)
def get_ticket(ticket_id: int, session: SessionDep, _agent: CurrentAgentDep) -> TicketDetailOut:
    try:
        return get_ticket_detail(session, ticket_id)
    except TicketNotFoundError as exc:
        raise HTTPException(status.HTTP_404_NOT_FOUND, str(exc)) from exc


@router.patch("/{ticket_id}/status", response_model=TicketOut)
def patch_status(
    ticket_id: int, payload: StatusUpdate, session: SessionDep, _agent: CurrentAgentDep
) -> TicketOut:
    try:
        return update_status(session, ticket_id, payload.status)
    except TicketNotFoundError as exc:
        raise HTTPException(status.HTTP_404_NOT_FOUND, str(exc)) from exc


@router.patch("/{ticket_id}/category", response_model=TicketOut)
def patch_category(
    ticket_id: int, payload: CategoryUpdate, session: SessionDep, _agent: CurrentAgentDep
) -> TicketOut:
    try:
        return update_category(session, ticket_id, payload.category)
    except TicketNotFoundError as exc:
        raise HTTPException(status.HTTP_404_NOT_FOUND, str(exc)) from exc
