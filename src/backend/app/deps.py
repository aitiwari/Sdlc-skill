"""Shared FastAPI dependencies: DB session passthrough and auth guard."""

from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlmodel import Session

from app.core.security import decode_access_token
from app.db.session import get_session
from app.models.agent import Agent
from app.services.auth_service import get_agent_by_id

bearer_scheme = HTTPBearer(auto_error=False)

SessionDep = Annotated[Session, Depends(get_session)]


def get_current_agent(
    session: SessionDep,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)],
) -> Agent:
    """Resolves the Bearer token to an Agent, or raises 401 (NFR-003)."""
    if credentials is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Missing bearer token")

    subject = decode_access_token(credentials.credentials)
    if subject is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid or expired token")

    try:
        agent_id = int(subject)
    except (TypeError, ValueError):
        # A validly-signed token whose subject isn't an integer agent id --
        # never produced by our own create_access_token, but the input is
        # still attacker/future-format influenced, so it must not crash the
        # request with an unhandled ValueError (CR-002).
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token subject") from None

    agent = get_agent_by_id(session, agent_id)
    if agent is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Agent no longer exists")

    return agent


CurrentAgentDep = Annotated[Agent, Depends(get_current_agent)]
