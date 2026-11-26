from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    service_name: str = "order-service"
    service_port: int = 8003
    database_url: str = "postgresql+asyncpg://order_user:order_pass_secret@postgres:5432/order_db"
    jwt_secret_key: str = "bookstore3p_super_secret_jwt_key_change_in_production"
    jwt_algorithm: str = "HS256"
    internal_service_token: str = "bookstore3p_internal_service_secret_token"
    catalog_service_url: str = "http://catalog-service:8002"
    shipping_service_url: str = "http://shipping-service:8004"
    payment_service_url: str = "http://payment-service:8005"


@lru_cache
def get_settings() -> Settings:
    return Settings()
