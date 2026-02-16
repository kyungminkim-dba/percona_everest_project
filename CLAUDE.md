# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 언어 및 커뮤니케이션 규칙
- 기본 응답 언어: 한국어
- 코드 주석: 한국어로 작성
- 커밋 메시지: 한국어로 작성
- 문서화: 한국어로 작성
- 변수명/함수명: 영어 (코드 표준 준수)

## 프로젝트 개요
Percona Everest DB 프로비저닝 자동화 시스템. Ollama LLM을 활용해 자연어 명령을 Everest API 호출로 변환하는 FastAPI 백엔드 + Typer CLI 구조.

## 개발 환경 명령어

```bash
# 의존성 설치 (uv 패키지 매니저 사용)
uv sync

# 개발 서버 실행
uvicorn backend.main:app --reload

# 테스트 전체 실행
pytest

# 특정 테스트 파일 실행
pytest tests/test_backend/test_main.py

# 특정 테스트 클래스/함수 실행
pytest tests/test_backend/test_settings.py::TestSettings::test_default_values

# 상세 출력으로 테스트
pytest -v
```

## 아키텍처

### 레이어 구조
```
CLI (typer) ──→ Backend API (fastapi) ──→ Services ──→ Clients (httpx/ollama)
                       │                     │              │
                       ▼                     ▼              ▼
                   Routers              Models/DB      Everest API, Ollama
```

- `backend/main.py` — FastAPI 앱 엔트리포인트. 전역 예외 핸들러 3단계: `HTTPException` → `RequestValidationError` → `Exception`. 모든 에러 응답은 `{"error": {"code": N, "message": "..."}}` 형식.
- `backend/config/settings.py` — `pydantic-settings` 기반 `Settings` 클래스. `get_settings()`는 `@lru_cache` 싱글톤. 테스트에서 설정 변경 시 반드시 `get_settings.cache_clear()` 호출 필요.
- `backend/config/logging_config.py` — `JsonFormatter`로 구조화 JSON 로깅. `RequestLoggingMiddleware`가 모든 HTTP 요청/응답을 자동 로깅.
- `backend/routers/` — FastAPI APIRouter 모듈. `main.py`에서 `app.include_router()`로 등록.
- `backend/services/` — 비즈니스 로직. 라우터에서 호출, 클라이언트/DB를 조합.
- `backend/clients/` — Everest API, Ollama 등 외부 서비스 HTTP 클라이언트.
- `backend/prompts/` — LLM 프롬프트 템플릿.
- `backend/db/` — SQLModel DB 연결/세션 관리. MySQL(PyMySQL) + Alembic 마이그레이션.
- `backend/models/` — Pydantic 요청/응답 스키마 + SQLModel 테이블 모델.
- `cli/commands/` — Typer 서브커맨드 정의.

### 설정 로드 흐름
`.env` 파일 → `pydantic-settings`의 `BaseSettings` → `get_settings()` 싱글톤 → 앱 전역에서 참조. 필수 환경변수(`EVEREST_URL`, `EVEREST_USERNAME`, `EVEREST_PASSWORD`, `META_DB_USER`, `META_DB_PASSWORD`)가 누락되면 앱 시작 시 `ValidationError` 발생.

### 테스트 패턴
`tests/conftest.py`의 `_set_test_env` fixture가 `autouse=True`로 모든 테스트에 필수 환경변수를 자동 주입. `client` fixture는 매번 `get_settings.cache_clear()` 후 새 `TestClient`를 생성하여 설정 격리를 보장.

## Task Master AI Instructions
**Import Task Master's development workflow commands and guidelines, treat as if import is in the main CLAUDE.md file.**
@./.taskmaster/CLAUDE.md
