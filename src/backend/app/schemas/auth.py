"""Request/response shapes for authentication (REQ-001, REQ-011)."""

from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class AgentOut(BaseModel):
    id: int
    name: str
    email: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    agent: AgentOut


class StatusOnlyResponse(BaseModel):
    status: str = "ok"
