"""Application configuration, loaded once from environment variables."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

# Exposed as a constant (not just an inline default) so callers -- notably
# the startup check in app.main -- can detect "the operator never set a
# real secret" without hardcoding the string a second time (CR-001).
DEFAULT_JWT_SECRET = "dev-secret-change-me"


class Settings(BaseSettings):
    """All runtime configuration lives here. No hardcoded URLs, keys or
    connection strings anywhere else in the app."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    database_url: str = "sqlite:///./app.db"
    jwt_secret: str = DEFAULT_JWT_SECRET
    jwt_algorithm: str = "HS256"
    jwt_expires_minutes: int = 480
    cors_origins: str = "http://localhost:5173"
    seed_on_startup: bool = True

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]

    @property
    def uses_default_jwt_secret(self) -> bool:
        return self.jwt_secret == DEFAULT_JWT_SECRET


@lru_cache
def get_settings() -> Settings:
    return Settings()
