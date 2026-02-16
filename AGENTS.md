<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# percona-everest

## Purpose
Percona Everest DB 프로비저닝 자동화 시스템. 자연어 기반 CLI와 REST API를 통해 Percona Everest 클러스터의 데이터베이스 인스턴스를 생성, 관리, 모니터링하는 Python 애플리케이션이다. Ollama LLM을 활용하여 자연어 명령을 Everest API 호출로 변환한다.

## Key Files

| File | Description |
|------|-------------|
| `pyproject.toml` | 프로젝트 의존성 및 빌드 설정 (Python >=3.11, FastAPI, Typer, Ollama 등) |
| `.env.example` | 환경변수 템플릿 (Everest API, Ollama, Meta DB, 앱 설정) |
| `.gitignore` | Git 추적 제외 패턴 |
| `.python-version` | Python 버전 고정 파일 |
| `CLAUDE.md` | AI 에이전트용 프로젝트 지침 |

## Subdirectories

| Directory | Purpose |
|-----------|---------|
| `backend/` | FastAPI 기반 REST API 서버 (see `backend/AGENTS.md`) |
| `cli/` | Typer 기반 CLI 인터페이스 (see `cli/AGENTS.md`) |
| `tests/` | pytest 테스트 스위트 (see `tests/AGENTS.md`) |

## For AI Agents

### Working In This Directory
- Python 3.11 이상 필수. 패키지 관리자로 `uv` 사용
- 의존성 추가/변경 시 `pyproject.toml` 수정 후 `uv sync` 실행
- 환경변수는 `.env` 파일로 관리 (`.env.example` 참조)
- 한국어 코드 주석 및 커밋 메시지 규칙 준수

### Testing Requirements
- `pytest tests/` 로 전체 테스트 실행
- `pythonpath = ["."]` 설정으로 루트에서 import 가능
- 테스트 시 환경변수는 `conftest.py`에서 자동 설정됨

### Common Patterns
- pydantic-settings 기반 환경 설정 (`Settings` 클래스)
- `lru_cache`로 싱글톤 패턴 구현
- JSON 구조화 로깅
- 전역 예외 핸들러로 표준 에러 응답 형식 유지

## Dependencies

### External
- `fastapi==0.129.0` - REST API 프레임워크
- `typer==0.23.1` - CLI 프레임워크
- `httpx==0.28.1` - 비동기 HTTP 클라이언트
- `pydantic==2.12.5` - 데이터 검증 및 직렬화
- `pydantic-settings` - 환경변수 기반 설정
- `sqlmodel` - SQL ORM (SQLAlchemy + Pydantic)
- `alembic` - DB 마이그레이션
- `pymysql` - MySQL 드라이버
- `ollama==0.6.1` - Ollama LLM 클라이언트
- `uvicorn` - ASGI 서버
- `rich` - 터미널 출력 포매팅
- `pyyaml` - YAML 파서

<!-- MANUAL: 수동으로 추가된 노트는 이 줄 아래에 작성하면 재생성 시에도 보존됩니다 -->
