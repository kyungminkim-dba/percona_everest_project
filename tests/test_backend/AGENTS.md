<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# test_backend

## Purpose
backend 모듈에 대한 단위 테스트 및 통합 테스트. FastAPI 앱, 설정, 로깅 시스템의 동작을 검증한다.

## Key Files

| File | Description |
|------|-------------|
| `test_main.py` | FastAPI 앱 테스트: 헬스체크(200), 404 에러 응답, 500 에러 핸들링 |
| `test_settings.py` | Settings 클래스 테스트: 환경변수 로드, 기본값, 필수값 누락, 커스텀값 |
| `test_logging.py` | 로깅 시스템 테스트: JSON 포맷, 로그 레벨 변경, 예외 정보 포함 |
| `__init__.py` | 패키지 초기화 |

## For AI Agents

### Working In This Directory
- 테스트 클래스명: `TestXxx` 패턴 (예: `TestHealthCheck`, `TestSettings`)
- `client` fixture: `tests/conftest.py` 에서 제공하는 `TestClient`
- 환경변수 변경 테스트 시: `monkeypatch.setenv()` + `get_settings.cache_clear()`
- `raise_server_exceptions=False` 로 500 에러 테스트 가능

### Testing Requirements
- 새 backend 모듈 추가 시 대응하는 `test_*.py` 파일 생성
- 정상 경로 + 에러 경로 모두 테스트
- `assert response.status_code == ...` 로 HTTP 상태 코드 검증

### Common Patterns
- 클래스 기반 테스트 그룹핑
- `client.get()` / `client.post()` 로 API 호출
- `response.json()` 으로 응답 본문 파싱 후 assert

## Dependencies

### Internal
- `backend.main` - FastAPI 앱 (`app`)
- `backend.config.settings` - `Settings`, `get_settings`
- `backend.config.logging_config` - `JsonFormatter`, `setup_logging`

### External
- `pytest` - 테스트 프레임워크
- `fastapi.testclient` - `TestClient`

<!-- MANUAL: -->
