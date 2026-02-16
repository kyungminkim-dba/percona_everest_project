"""pydantic-settings 기반 애플리케이션 설정."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """애플리케이션 환경 설정."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    # Everest API
    EVEREST_URL: str
    EVEREST_USERNAME: str
    EVEREST_PASSWORD: str

    # Ollama
    OLLAMA_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.1:8b"

    # 메타 DB
    META_DB_HOST: str = "127.0.0.1"
    META_DB_PORT: int = 3306
    META_DB_USER: str
    META_DB_PASSWORD: str
    META_DB_NAME: str = "percona_everest"

    # 앱 설정
    LOG_LEVEL: str = "INFO"
    API_PREFIX: str = "/api/v1"


@lru_cache
def get_settings() -> Settings:
    """캐시된 Settings 인스턴스 반환."""
    return Settings()
