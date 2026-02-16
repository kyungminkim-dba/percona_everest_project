<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# config

## Purpose
애플리케이션 환경 설정 및 로깅 구성 모듈. pydantic-settings를 통해 `.env` 파일과 환경변수에서 설정을 로드하고, 구조화된 JSON 로깅 시스템을 제공한다.

## Key Files

| File | Description |
|------|-------------|
| `settings.py` | `Settings` 클래스 정의 (Everest API, Ollama, Meta DB, 앱 설정). `get_settings()` 싱글톤 팩토리 |
| `logging_config.py` | `JsonFormatter` (JSON 로그 포맷), `setup_logging()` 초기화, `RequestLoggingMiddleware` (HTTP 요청 로깅) |
| `__init__.py` | 패키지 초기화 |

## Subdirectories

| Directory | Purpose |
|-----------|---------|
| `presets/` | DB 엔진별 프로비저닝 프리셋 설정 (향후 구현 예정) |

## For AI Agents

### Working In This Directory
- 새 설정 추가 시 `Settings` 클래스에 필드 추가 + `.env.example` 업데이트
- 필수 설정은 기본값 없이 정의 (누락 시 `ValidationError` 발생)
- 선택 설정은 기본값 제공
- `get_settings()`는 `@lru_cache` 데코레이터 사용 → 테스트 시 `cache_clear()` 필수

### Testing Requirements
- `tests/test_backend/test_settings.py` 에서 설정 클래스 테스트
- `tests/test_backend/test_logging.py` 에서 로깅 테스트
- 환경변수 mock 시 반드시 `get_settings.cache_clear()` 호출

### Common Patterns
- `BaseSettings` + `SettingsConfigDict(env_file=".env")` 패턴
- `@lru_cache` 싱글톤 패턴
- `BaseHTTPMiddleware` 상속으로 미들웨어 구현

## Dependencies

### Internal
- `backend.main` 에서 import하여 사용

### External
- `pydantic-settings` - 환경변수 기반 설정
- `starlette` - 미들웨어 베이스 클래스

<!-- MANUAL: -->
