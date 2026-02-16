"""pytest 공통 fixture."""

import os

import pytest
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True)
def _set_test_env(monkeypatch):
    """테스트용 환경변수 설정."""
    monkeypatch.setenv("EVEREST_URL", "https://test.everest.local")
    monkeypatch.setenv("EVEREST_USERNAME", "admin")
    monkeypatch.setenv("EVEREST_PASSWORD", "password")
    monkeypatch.setenv("META_DB_USER", "root")
    monkeypatch.setenv("META_DB_PASSWORD", "root")


@pytest.fixture
def client():
    """FastAPI TestClient fixture."""
    # lru_cache 초기화를 위해 매번 새로 임포트
    from backend.config.settings import get_settings

    get_settings.cache_clear()

    from backend.main import app

    return TestClient(app)
