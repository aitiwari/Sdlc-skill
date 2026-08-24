"""Auth routes: login issues a JWT, logout is a documented no-op for a
stateless token (REQ-001, REQ-011)."""

from fastapi import APIRouter, HTTPException, status

from app.deps import CurrentAgentDep, SessionDep
from app.schemas.auth import LoginRequest, StatusOnlyResponse, TokenResponse
from app.services.auth_service import InvalidCredentialsError, authenticate

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, session: SessionDep) -> TokenResponse:
    try:
        return authenticate(session, payload.email, payload.password)
    except InvalidCredentialsError as exc:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, str(exc)) from exc


@router.post("/logout", response_model=StatusOnlyResponse)
def logout(_agent: CurrentAgentDep) -> StatusOnlyResponse:
    # Tokens are stateless JWTs with a short expiry; there is no server-side
    # session to invalidate. The client discards the token on logout.
    return StatusOnlyResponse()
