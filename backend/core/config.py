from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    project_name: str = "Career Operating System"
    version: str = "0.1.0"
    app_env: str = Field(default="development", alias="APP_ENV")
    database_url: str = Field(
        default="postgresql+asyncpg://jobos:jobos@localhost:5432/jobos",
        alias="DATABASE_URL",
    )
    redis_url: str = Field(default="redis://localhost:6379/0", alias="REDIS_URL")
    career_profile_path: Path = Field(default=Path("backend/career_profile.json"), alias="CAREER_PROFILE_PATH")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    api_prefix: str = "/api"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
