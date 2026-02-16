# OMC Notepad

## Priority Context
Percona Everest DB 프로비저닝 자동화 프로젝트. uv+Python3.11, FastAPI, Typer CLI. **태스크 #1 완료.** 다음: #2,#3,#4,#5 병렬 가능. `task-master next` 로 확인.

## Working Memory

## [2026-02-16] 세션 3 - Task #1 구현 완료

### 완료된 작업 (Task #1: 프로젝트 기반 구조 및 환경 설정 시스템 구축)

#### 1.1 uv 프로젝트 초기화 및 pyproject.toml
- `uv init --python 3.11`로 프로젝트 초기화
- 13개 의존성: fastapi==0.129.0, typer==0.23.1, httpx==0.28.1, pydantic==2.12.5, pydantic-settings, sqlmodel, alembic, pymysql, ollama==0.6.1, uvicorn, rich, pyyaml, python-dotenv
- dev 의존성: pytest, pytest-asyncio
- `.gitignore` Python 항목 추가

#### 1.2 프로젝트 디렉토리 구조
- backend/ (routers, services, clients, models, db, prompts, config/presets)
- cli/ (commands)
- tests/ (test_backend, test_cli, conftest.py)
- 총 14개 __init__.py 생성

#### 1.3 Settings 클래스 (`backend/config/settings.py`)
- pydantic-settings BaseSettings 기반
- 필수: EVEREST_URL, EVEREST_USERNAME, EVEREST_PASSWORD, META_DB_USER, META_DB_PASSWORD
- 기본값: OLLAMA_URL, OLLAMA_MODEL, META_DB_HOST/PORT/NAME, LOG_LEVEL, API_PREFIX
- `@lru_cache` get_settings() 함수
- `.env.example` 업데이트 완료

#### 1.4 FastAPI 앱 (`backend/main.py`)
- FastAPI 앱 (title="Percona Everest Provisioner", version="0.1.0")
- 전역 예외 핸들러: HTTPException→JSON, RequestValidationError→422, Exception→500
- `starlette.exceptions.HTTPException` 임포트 (라우터 레벨 404 처리)
- 헬스체크: `GET /api/v1/health` → `{"status": "ok"}`
- lifespan에서 로깅 초기화

#### 1.5 로깅 시스템 (`backend/config/logging_config.py`)
- JsonFormatter: JSON 포맷 로그 (timestamp, level, logger, message, exception)
- setup_logging(): 루트 로거 + uvicorn 로거 통합
- RequestLoggingMiddleware: 요청 처리 시간 기록

### 테스트 (10개 전체 통과)
- `test_settings.py` (4개): 환경변수 생성, 기본값, 필수값 누락, 커스텀값
- `test_main.py` (3개): 헬스체크 200, 404 JSON 에러, 500 JSON 에러
- `test_logging.py` (3개): JSON 포맷, 로그 레벨, 예외 로깅

### 검증 완료
- `uv run pytest tests/ -v` → 10개 통과
- `uvicorn backend.main:app` → 서버 정상 기동
- curl 헬스체크/404 응답 정상
- Task Master에서 #1 및 서브태스크 1.1~1.5 모두 **done** 처리 완료

### 다음 작업 가능 태스크
- #2: 메타 DB 연결 및 SQLModel 스키마 구축 (depends: #1 ✅)
- #3: YAML 프리셋 관리 시스템 (depends: #1 ✅)
- #4: Percona Everest API 클라이언트 (depends: #1 ✅)
- #5: Ollama LLM 클라이언트 (depends: #1 ✅)

---

## [2026-02-15] 세션 2 - Task Master 설정 완료 & 구현 준비

### 완료된 작업 (이번 세션)
1. ✅ `task-master parse-prd .taskmaster/docs/prd.md` → **10개 메인 태스크** 생성
2. ✅ `task-master analyze-complexity --research` → 복잡도 분석 완료
3. ✅ `task-master expand --all --research` → **56개 서브태스크** 생성
4. ✅ 구현 계획 세션노트 작성

### 태스크 구조 요약 (10개 메인 / 56개 서브)

| ID | 태스크 | 우선순위 | 복잡도 | 서브태스크 | 상태 |
|----|--------|----------|--------|-----------|------|
| 1 | 프로젝트 기반 구조 및 환경 설정 시스템 구축 | high | 5 | 5개 (1.1~1.5) | pending |
| 2 | 메타 DB 연결 및 SQLModel 스키마 구축 | high | 6 | 6개 (2.1~2.6) | pending (←1) |
| 3 | YAML 프리셋 관리 시스템 구현 | medium | 4 | 4개 (3.1~3.4) | pending (←1) |
| 4 | Percona Everest API 클라이언트 및 JWT 토큰 관리 | high | 7 | 6개 (4.1~4.6) | pending (←1) |
| 5 | Ollama LLM 클라이언트 및 자연어 파라미터 추출기 | high | 6 | 5개 (5.1~5.5) | pending (←1) |
| 6 | DB 클러스터 프로비저닝 오케스트레이션 서비스 | high | **9** | 8개 (6.1~6.8) | pending (←2,3,4,5) |
| 7 | 클러스터 관리 REST API 엔드포인트 | high | 5 | 5개 (7.1~7.5) | pending (←6) |
| 8 | Typer 기반 CLI 클라이언트 | medium | 6 | 6개 (8.1~8.6) | pending (←7) |
| 9 | Docker 컨테이너화 및 배포 설정 | medium | 4 | 4개 (9.1~9.4) | pending (←7) |
| 10 | AI SQL/DDL 검수 기능 구현 (Phase 2) | low | 7 | 7개 (10.1~10.7) | pending (←5,7) |

### 의존성 체인 (크리티컬 패스)
```
#1 (기반 구조) ← 여기서부터 시작!
 ├→ #2 (DB/SQLModel)  ─┐
 ├→ #3 (YAML 프리셋)   ├→ #6 (오케스트레이션) → #7 (REST API) ─┬→ #8 (CLI)
 ├→ #4 (Everest API)  ─┤                                       ├→ #9 (Docker)
 └→ #5 (Ollama LLM)   ─┘                                       └→ #10 (AI 검수)
```

### 다음 세션에서 할 일 (태스크 #1 구현)
```bash
task-master set-status --id=1 --status=in-progress
task-master show 1    # 상세 확인
```

**서브태스크 순서:**
1. **1.1** uv 프로젝트 초기화 및 pyproject.toml 의존성 설정
2. **1.2** 프로젝트 디렉토리 구조 생성 (backend/, cli/, tests/ 등)
3. **1.3** pydantic-settings 기반 Settings 클래스 구현
4. **1.4** FastAPI 앱 생성 및 전역 예외 핸들러 등록
5. **1.5** 구조화된 로깅 시스템 설정

**#1 완료 후 → #2, #3, #4, #5 병렬 진행 가능**

### 주요 파일 위치
- PRD: `.taskmaster/docs/prd.md`
- SQL 검수 규칙: `.taskmaster/docs/sql-review-rules.md`
- 태스크 DB: `.taskmaster/tasks/tasks.json`
- 복잡도 리포트: `.taskmaster/reports/task-complexity-report.json`
- 프로젝트 설정: `.taskmaster/config.json`
- 환경변수 예시: `.env.example`

---

## [2026-02-15] 세션 1 - PRD 작성 & 기술 조사

#### 확정된 기술 스택
- **백엔드**: Python 3.11+, FastAPI 0.129.0, Pydantic 2.12.5
- **CLI**: Typer 0.23.1 (Thin Client → FastAPI API 호출)
- **HTTP**: httpx 0.28.1
- **ORM**: SQLModel + Alembic, 메타 DB: MySQL 127.0.0.1:3306 (PyMySQL)
- **LLM**: Ollama 0.6.1 (llama3.1:8b)
- **패키지 관리**: uv
- **인프라**: Percona Everest v1.11.0
- **테스트/배포**: pytest, Docker Compose

#### Percona Everest API 핵심 정보
- 인증: JWT Bearer Token (`POST /v1/session`, 24시간 유효)
- 엔드포인트: `/v1/namespaces/{namespace}/database-clusters`
- MySQL 엔진 타입: `pxc`, 설정: `spec.engine.config`에 my.cnf 형식
- 접속 정보: `GET .../database-clusters/{name}/credentials`

#### 서비스-Namespace 매핑
- 고도몰 → `godomall`, 샵바이 → `shopby`, 공통 → `common`

#### 메타 DB 테이블
- `cluster_request`: 신청 이력 (PK: cluster_request_no)
- `cluster_info`: 클러스터 정보 (PK: cluster_info_no)
- FK 금지, 인덱스만, COMMENT 필수, snake_case

#### PRD 파일
- ✅ `.taskmaster/docs/prd.md` 완성
- ✅ `.taskmaster/docs/sql-review-rules.md` 완성

## MANUAL
- CLI 이름: `everest` (everest create/list/status/delete/review)
- 아키텍처: CLI(Thin Client) → FastAPI 서버 → Everest API / Ollama / MySQL
- 프로젝트 경로: `/Users/nhncommerce/Desktop/kim-kyung-min/클로드코드_프로젝트/percona_everest`

