<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# tests

## Purpose
pytest 기반 테스트 스위트. backend API와 CLI 기능에 대한 단위 테스트 및 통합 테스트를 포함한다.

## Key Files

| File | Description |
|------|-------------|
| `conftest.py` | 공통 pytest fixture. 테스트 환경변수 설정(`_set_test_env`), FastAPI `TestClient` 제공 |
| `__init__.py` | 패키지 초기화 |

## Subdirectories

| Directory | Purpose |
|-----------|---------|
| `test_backend/` | backend 모듈 테스트 (see `test_backend/AGENTS.md`) |
| `test_cli/` | CLI 모듈 테스트 (see `test_cli/AGENTS.md`) |

## For AI Agents

### Working In This Directory
- `conftest.py`의 `_set_test_env` fixture가 `autouse=True`로 모든 테스트에 자동 적용
- `get_settings.cache_clear()` 호출 후 새 `TestClient` 생성 패턴 사용
- 환경변수 변경이 필요한 테스트는 `monkeypatch`와 `cache_clear()` 조합 사용

### Testing Requirements
- `pytest tests/` 로 전체 실행
- `pytest tests/test_backend/` 로 backend만 실행
- `pytest -v` 로 상세 출력

### Common Patterns
- 클래스 기반 테스트 그룹핑 (`class TestXxx:`)
- `monkeypatch`로 환경변수 mock
- `lru_cache` 초기화 패턴: `get_settings.cache_clear()` → `Settings()` 재생성

## Dependencies

### Internal
- `backend.main` - FastAPI 앱 인스턴스
- `backend.config.settings` - Settings 클래스

### External
- `pytest` - 테스트 프레임워크
- `pytest-asyncio` - 비동기 테스트 지원
- `fastapi.testclient` - API 테스트 클라이언트

<!-- MANUAL: -->
