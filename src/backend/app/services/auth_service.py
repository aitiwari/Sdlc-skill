"""Authentication business logic (REQ-001, REQ-011)."""

from sqlmodel import Session, select

from app.core.security import create_access_token, verify_password
from app.models.agent import Agent
from app.schemas.auth import AgentOut, TokenResponse


class InvalidCredentialsError(Exception):
    """Raised when the email/password pair does not match a known agent."""


def authenticate(session: Session, email: str, password: str) -> TokenResponse:
    agent = session.exec(select(Agent).where(Agent.email == email)).first()
    if agent is None or not verify_password(password, agent.password_hash):
        raise InvalidCredentialsError("Invalid email or password")

    token = create_access_token(subject=str(agent.id))
    return TokenResponse(
        access_token=token,
        agent=AgentOut(id=agent.id, name=agent.name, email=agent.email),
    )


def get_agent_by_id(session: Session, agent_id: int) -> Agent | None:
    return session.get(Agent, agent_id)
