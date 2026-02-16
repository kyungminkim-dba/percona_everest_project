"""Settings 클래스 테스트."""

import pytest
from pydantic import ValidationError

from backend.config.settings import Settings, get_settings


class TestSettings:
    """Settings 클래스 단위 테스트."""

    def test_settings_from_env(self):
        """환경변수로 Settings 정상 생성 확인."""
        settings = get_settings()
        assert settings.EVEREST_URL == "https://test.everest.local"
        assert settings.EVEREST_USERNAME == "admin"
        assert settings.EVEREST_PASSWORD == "password"
        assert settings.META_DB_USER == "root"

    def test_default_values(self):
        """기본값 동작 확인."""
        settings = get_settings()
        assert settings.OLLAMA_URL == "http://localhost:11434"
        assert settings.OLLAMA_MODEL == "llama3.1:8b"
        assert settings.META_DB_HOST == "127.0.0.1"
        assert settings.META_DB_PORT == 3306
        assert settings.META_DB_NAME == "percona_everest"
        assert settings.LOG_LEVEL == "INFO"
        assert settings.API_PREFIX == "/api/v1"

    def test_missing_required_fields(self, monkeypatch):
        """필수값 누락 시 ValidationError 확인."""
        get_settings.cache_clear()
        monkeypatch.delenv("EVEREST_URL", raising=False)
        monkeypatch.delenv("EVEREST_USERNAME", raising=False)
        monkeypatch.delenv("EVEREST_PASSWORD", raising=False)
        monkeypatch.delenv("META_DB_USER", raising=False)
        monkeypatch.delenv("META_DB_PASSWORD", raising=False)

        with pytest.raises(ValidationError):
            Settings()

    def test_custom_values(self, monkeypatch):
        """커스텀 환경변수 값 반영 확인."""
        get_settings.cache_clear()
        monkeypatch.setenv("OLLAMA_MODEL", "mistral:7b")
        monkeypatch.setenv("LOG_LEVEL", "DEBUG")
        monkeypatch.setenv("META_DB_PORT", "3307")

        settings = Settings()
        assert settings.OLLAMA_MODEL == "mistral:7b"
        assert settings.LOG_LEVEL == "DEBUG"
        assert settings.META_DB_PORT == 3307
