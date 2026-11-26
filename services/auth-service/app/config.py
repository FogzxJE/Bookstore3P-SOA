from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    service_name: str = "auth-service"
    service_port: int = 8001
    database_url: str = "postgresql+asyncpg://auth_user:auth_pass_secret@postgres:5432/auth_db"
    jwt_secret_key: str = "bookstore3p_super_secret_jwt_key_change_in_production"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 120
    internal_service_token: str = "bookstore3p_internal_service_secret_token"


@lru_cache
def get_settings() -> Settings:
    return Settings()
