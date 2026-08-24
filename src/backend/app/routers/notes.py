"""Note route: add a note to a ticket (REQ-008)."""

from fastapi import APIRouter, HTTPException, status

from app.deps import CurrentAgentDep, SessionDep
from app.schemas.note import NoteCreate, NoteOut
from app.services.ticket_service import TicketNotFoundError, add_note

router = APIRouter(prefix="/tickets", tags=["notes"])


@router.post("/{ticket_id}/notes", response_model=NoteOut, status_code=status.HTTP_201_CREATED)
def post_note(
    ticket_id: int, payload: NoteCreate, session: SessionDep, agent: CurrentAgentDep
) -> NoteOut:
    try:
        return add_note(session, ticket_id, agent, payload.body)
    except TicketNotFoundError as exc:
        raise HTTPException(status.HTTP_404_NOT_FOUND, str(exc)) from exc
