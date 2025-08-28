# backend/app/core/config.py
from typing import Final
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # ---- variables con tipos explícitos ----
    DATABASE_URL: str
    REDIS_URL: str
    JWT_SECRET: str
    JWT_EXPIRE_MINUTES: int = 60
    CORS_ORIGINS: str = "http://localhost:5173"

    # ---- config pydantic-settings v2 ----
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

# 👇 clave: tipar la instancia
settings: Final[Settings] = Settings()  # type: ignore[call-arg]

