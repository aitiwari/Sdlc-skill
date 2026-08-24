"""Direct unit tests for app.core.security -- password hashing and JWT
helpers had no dedicated coverage before the phase 5 code review (CR-005),
only indirect coverage through the auth routes."""

from datetime import datetime, timedelta, timezone

from jose import jwt

from app.core.config import get_settings
from app.core.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


def test_hash_password_round_trip():
    hashed = hash_password("agent1234")
    assert hashed != "agent1234"
    assert verify_password("agent1234", hashed) is True


def test_verify_password_rejects_wrong_password():
    hashed = hash_password("agent1234")
    assert verify_password("wrong-password", hashed) is False


def test_hash_password_produces_different_hashes_for_same_input():
    # bcrypt salts each hash, so two hashes of the same password differ but
    # both still verify.
    first = hash_password("agent1234")
    second = hash_password("agent1234")
    assert first != second
    assert verify_password("agent1234", first) is True
    assert verify_password("agent1234", second) is True


def test_create_and_decode_access_token_round_trip():
    token = create_access_token(subject="42")
    assert decode_access_token(token) == "42"


def test_decode_access_token_rejects_garbage():
    assert decode_access_token("not-a-real-token") is None


def test_decode_access_token_rejects_wrong_signature():
    # Signed with a different secret than the app uses -- must not validate.
    bad_token = jwt.encode({"sub": "1"}, "a-different-secret", algorithm="HS256")
    assert decode_access_token(bad_token) is None


def test_decode_access_token_rejects_expired_token():
    settings = get_settings()
    expired_payload = {
        "sub": "1",
        "exp": datetime.now(timezone.utc) - timedelta(minutes=1),
    }
    expired_token = jwt.encode(expired_payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)
    assert decode_access_token(expired_token) is None
