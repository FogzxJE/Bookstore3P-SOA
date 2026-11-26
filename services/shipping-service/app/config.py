from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    service_name: str = "shipping-service"
    service_port: int = 8004
    database_url: str = "postgresql+asyncpg://shipping_user:shipping_pass_secret@postgres:5432/shipping_db"
    jwt_secret_key: str = "bookstore3p_super_secret_jwt_key_change_in_production"
    jwt_algorithm: str = "HS256"
    internal_service_token: str = "bookstore3p_internal_service_secret_token"
    order_service_url: str = "http://order-service:8003"


@lru_cache
def get_settings() -> Settings:
    return Settings()
