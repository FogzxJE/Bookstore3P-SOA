from functools import lru_cache
from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    service_name: str = "payment-service"
    service_port: int = 8005
    database_url: str = "postgresql+asyncpg://payment_user:payment_pass_secret@postgres:5432/payment_db"
    jwt_secret_key: str = "bookstore3p_super_secret_jwt_key_change_in_production"
    jwt_algorithm: str = "HS256"
    internal_service_token: str = "bookstore3p_internal_service_secret_token"
    order_service_url: str = "http://order-service:8003"
    public_base_url: str = "http://localhost:8080"
    vnpay_tmn_code: str = "YOUR_VNPAY_TMN_CODE"
    vnpay_hash_secret: str = "YOUR_VNPAY_HASH_SECRET"
    vnpay_payment_url: str = "https://sandbox.vnpayment.vn/paymentv2/vpcpay.html"
    vnpay_return_url: str = ""
    vnpay_ipn_url: str = ""

    @model_validator(mode="after")
    def resolve_vnpay_urls(self) -> "Settings":
        base = self.public_base_url.rstrip("/")
        if not self.vnpay_return_url or "${PUBLIC_BASE_URL}" in self.vnpay_return_url:
            self.vnpay_return_url = f"{base}/payment-result.html"
        if not self.vnpay_ipn_url or "${PUBLIC_BASE_URL}" in self.vnpay_ipn_url:
            self.vnpay_ipn_url = f"{base}/api/v1/payments/vnpay/ipn"
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
