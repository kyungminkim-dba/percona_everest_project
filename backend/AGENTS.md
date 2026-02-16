<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# backend

## Purpose
FastAPI 기반 REST API 서버. Percona Everest 클러스터에 대한 DB 프로비저닝 요청을 처리하고, Ollama LLM을 통해 자연어 명령을 해석하며, 메타 DB에 프로비저닝 이력을 저장한다.

## Key Files

| File | Description |
|------|-------------|
| `main.py` | FastAPI 앱 엔트리포인트. 라이프사이클 관리, 전역 예외 핸들러, 헬스체크 라우트 정의 |
| `__init__.py` | 패키지 초기화 |

## Subdirectories

| Directory | Purpose |
|-----------|---------|
| `clients/` | Everest API, Ollama 등 외부 서비스 HTTP 클라이언트 (see `clients/AGENTS.md`) |
| `config/` | 환경 설정 및 로깅 구성 (see `config/AGENTS.md`) |
| `db/` | SQLModel 기반 DB 연결 및 세션 관리 (see `db/AGENTS.md`) |
| `models/` | Pydantic/SQLModel 데이터 모델 정의 (see `models/AGENTS.md`) |
| `prompts/` | LLM 프롬프트 템플릿 관리 (see `prompts/AGENTS.md`) |
| `routers/` | FastAPI 라우터 모듈 (see `routers/AGENTS.md`) |
| `services/` | 비즈니스 로직 서비스 레이어 (see `services/AGENTS.md`) |

## For AI Agents

### Working In This Directory
- `main.py`는 앱의 중심. 새 라우터 추가 시 `app.include_router()` 사용
- 모든 예외는 전역 핸들러가 JSON 표준 형식 `{"error": {"code": N, "message": "..."}}` 으로 변환
- 라이프사이클 이벤트(`lifespan`)에서 로깅 초기화 수행
- `uvicorn backend.main:app --reload` 로 개발 서버 실행

### Testing Requirements
- `tests/test_backend/` 에서 테스트 작성
- `TestClient(app)` fixture 사용 (`tests/conftest.py` 참조)
- 환경변수 mock은 `monkeypatch` 사용

### Common Patterns
- `get_settings()` 로 싱글톤 설정 접근
- `RequestLoggingMiddleware`로 모든 요청/응답 자동 로깅
- 예외 핸들러 계층: HTTPException → ValidationError → Exception

## Dependencies

### Internal
- `backend.config.settings` - 환경 설정 로드
- `backend.config.logging_config` - 로깅 초기화 및 미들웨어

### External
- `fastapi` - REST API 프레임워크
- `starlette` - ASGI 미들웨어/예외
- `uvicorn` - ASGI 서버

<!-- MANUAL: -->
