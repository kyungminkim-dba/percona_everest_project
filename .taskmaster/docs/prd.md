# Percona Everest DB 자동 프로비저닝 및 AI SQL 검수 플랫폼

---

## Problem Statement
개발자 로컬 DB와 실제 운영 환경의 설정 차이로 인해 배포 시 예기치 못한 쿼리 오류가 발생하고,
수동 DDL 검수 요청 및 수정 과정에서 커뮤니케이션 비용과 개발 지연이 발생한다.

## Target Users
- **개발자**: 운영/알파 환경과 동일한 스펙의 DB를 빠르게 필요로 하는 개발자
- **DBA**: SQL/DDL 검수 요청을 처리하는 DBA (AI 프리체크로 검수 부담 감소)

## Success Metrics
- 신규 DB 환경 구축 시간: 평균 1시간 → 5분 이내
- DBA 수동 검수 반려율: 50% 이상 감소
- 환경 차이로 인한 배포 장애 건수: 0건 지향

---

## Capability Tree

### Capability: 프로젝트 기반 설정 (Project Foundation)
프로젝트 초기 구조, 의존성 관리, 설정 시스템 등 모든 모듈의 기반이 되는 인프라 설정.

#### Feature: 프로젝트 초기 구조 설정
- **Description**: uv 기반 Python 프로젝트 초기화, 디렉토리 구조 생성, 의존성 설치
- **Inputs**: pyproject.toml 설정
- **Outputs**: 실행 가능한 프로젝트 뼈대 (backend/, cli/, tests/)
- **Behavior**: uv init, 디렉토리 생성, FastAPI 0.129.0, Typer 0.23.1, httpx 0.28.1, Pydantic 2.12.5, SQLModel, Alembic, ollama 0.6.1, PyMySQL 등 의존성 설치

#### Feature: 환경 설정 시스템
- **Description**: pydantic-settings 기반 설정 관리 (Everest URL, Ollama URL, 메타 DB 접속 정보 등)
- **Inputs**: 환경변수, .env 파일
- **Outputs**: Settings 싱글턴 객체
- **Behavior**: .env 파일 로드, 환경변수 오버라이드, 설정값 검증

#### Feature: 메타 DB 스키마 및 연결 설정
- **Description**: SQLModel + Alembic으로 메타 DB(MySQL 127.0.0.1:3306) 연결 및 스키마 마이그레이션
- **Inputs**: DB 접속 정보 (host, port, user, password, database)
- **Outputs**: 초기 테이블 (cluster_requests, clusters), 마이그레이션 이력
- **Behavior**: SQLModel 엔진/세션 설정, Alembic 초기화, 초기 마이그레이션 생성 및 실행

### Capability: Percona Everest API 연동 (Everest Integration)
Percona Everest REST API와 통신하여 DB 클러스터를 생성/조회/삭제하는 클라이언트 모듈.

#### Feature: JWT 토큰 자동 관리
- **Description**: Everest API 인증을 위한 JWT 토큰 자동 발급, 캐싱, 만료 전 갱신
- **Inputs**: Everest URL, username, password
- **Outputs**: 유효한 Bearer Token
- **Behavior**: POST /v1/session으로 토큰 발급, 메모리 캐싱, 만료 시간 추적, 만료 전 자동 갱신

#### Feature: DB 클러스터 CRUD 클라이언트
- **Description**: Everest API를 호출하여 DB 클러스터 생성, 목록 조회, 상태 조회, 삭제, 접속 정보 조회
- **Inputs**: namespace, 클러스터 스펙 (engine type, version, replicas, storage, config 등)
- **Outputs**: 클러스터 생성 결과, 클러스터 목록, 상태 정보, credentials (host, port, user, password, connectionUrl)
- **Behavior**: httpx로 Everest API 호출, JWT 토큰 자동 첨부, 에러 핸들링 및 재시도

### Capability: 서비스별 프리셋 매핑 (Preset Management)
고도몰/샵바이/공통 서비스별 MySQL 설정을 YAML 프리셋으로 관리하고 자동 적용.

#### Feature: YAML 프리셋 로더
- **Description**: YAML 파일에서 서비스별 MySQL 설정(my.cnf 파라미터)을 로드
- **Inputs**: YAML 프리셋 파일 경로 (godomall.yaml, shopby.yaml, common.yaml)
- **Outputs**: 서비스별 프리셋 딕셔너리 (서비스명 → my.cnf 설정 문자열)
- **Behavior**: YAML 파싱, 서비스-namespace 매핑 (고도몰→godomall, 샵바이→shopby, 공통→common), 설정값 검증

#### Feature: 프리셋 API 엔드포인트
- **Description**: GET /api/v1/presets, GET /api/v1/presets/{service}로 프리셋 조회
- **Inputs**: 서비스명 (선택)
- **Outputs**: 프리셋 목록 또는 특정 서비스 프리셋 상세
- **Behavior**: YAML 로더에서 프리셋 로드, JSON 응답 반환

### Capability: LLM 자연어 파싱 (NLP Parsing)
Ollama LLM(llama3.1:8b)을 활용하여 개발자의 자연어 요청에서 DB 생성 파라미터를 추출.

#### Feature: Ollama 클라이언트
- **Description**: Ollama API와 통신하는 클라이언트 (채팅 완성 요청)
- **Inputs**: 프롬프트 텍스트, 모델명 (llama3.1:8b)
- **Outputs**: LLM 응답 텍스트
- **Behavior**: ollama Python 라이브러리로 chat 요청, 타임아웃 처리, 에러 핸들링

#### Feature: 자연어 파라미터 추출기
- **Description**: 개발자의 자연어 요청에서 서비스명, 엔진, 버전, 리소스 등 파라미터를 구조화된 JSON으로 추출
- **Inputs**: 자연어 텍스트 (예: "고도몰용 MySQL 8.0 하나 만들어줘")
- **Outputs**: 구조화된 파라미터 JSON (service, engine, version, resources 등)
- **Behavior**: 프롬프트 템플릿에 자연어 삽입, LLM 호출, JSON 파싱, 누락 파라미터 기본값 적용, 파싱 실패 시 수동 입력 폴백

### Capability: DB 프로비저닝 오케스트레이션 (Provisioning)
자연어 파싱 → 프리셋 적용 → Everest API 호출 → 메타 DB 저장까지의 전체 프로비저닝 워크플로우.

#### Feature: 클러스터 생성 서비스
- **Description**: 파싱된 파라미터에 프리셋을 적용하고, Everest API로 클러스터를 생성하며, 메타 DB에 이력 저장
- **Inputs**: 파싱된 파라미터 (service, engine, version 등)
- **Outputs**: 생성된 클러스터 정보 (접속 정보 포함)
- **Behavior**: 서비스→namespace 매핑, 프리셋 로드→spec.engine.config 구성, Everest API 호출, credentials 조회, 메타 DB에 cluster_requests + clusters 레코드 저장

#### Feature: 클러스터 관리 서비스
- **Description**: 클러스터 목록 조회, 상태 확인, 삭제 기능 (메타 DB + Everest API 조합)
- **Inputs**: 클러스터 이름 또는 필터 조건
- **Outputs**: 클러스터 목록/상태/삭제 결과
- **Behavior**: 메타 DB 조회 + Everest API 상태 동기화, 삭제 시 메타 DB 상태 업데이트

#### Feature: 클러스터 API 엔드포인트
- **Description**: POST /api/v1/clusters/parse, POST /api/v1/clusters, GET /api/v1/clusters, GET /api/v1/clusters/{name}, DELETE /api/v1/clusters/{name}
- **Inputs**: 자연어 텍스트 또는 구조화된 파라미터
- **Outputs**: 파싱 결과, 생성 결과, 클러스터 목록/상태, 삭제 결과
- **Behavior**: 라우터에서 서비스 계층 호출, Pydantic 모델로 요청/응답 검증

### Capability: CLI 클라이언트 (CLI Interface)
Typer 기반 CLI로 FastAPI 서버 API를 호출하는 얇은 클라이언트.

#### Feature: CLI API 클라이언트
- **Description**: httpx로 FastAPI 서버와 통신하는 공통 클라이언트
- **Inputs**: 서버 URL, 엔드포인트, 요청 데이터
- **Outputs**: API 응답 데이터
- **Behavior**: httpx.Client 설정, 서버 URL 설정 파일에서 로드, 에러 핸들링 (서버 미응답, 인증 실패 등)

#### Feature: DB 생성 명령어 (everest create)
- **Description**: 자연어 또는 명시적 파라미터로 DB 생성 요청
- **Inputs**: 자연어 텍스트 또는 --service, --engine, --version 옵션
- **Outputs**: 생성된 DB 접속 정보 (테이블 또는 JSON 형식)
- **Behavior**: 자연어→POST /api/v1/clusters/parse→사용자 확인→POST /api/v1/clusters, 명시적 파라미터→직접 POST /api/v1/clusters

#### Feature: DB 관리 명령어 (everest list/status/delete)
- **Description**: 클러스터 목록 조회, 상태 확인, 삭제 명령어
- **Inputs**: 클러스터 이름 (status, delete), 없음 (list)
- **Outputs**: 테이블 형식의 클러스터 목록/상태, 삭제 확인 메시지
- **Behavior**: GET/DELETE API 호출, Rich 테이블 출력

#### Feature: 프리셋 명령어 (everest preset)
- **Description**: 프리셋 목록 및 상세 조회
- **Inputs**: 서비스명 (선택)
- **Outputs**: 프리셋 목록 또는 상세 설정 출력
- **Behavior**: GET /api/v1/presets 호출, 출력 포맷팅

#### Feature: 설정 명령어 (everest config)
- **Description**: CLI 설정 관리 (서버 URL, Ollama URL 등)
- **Inputs**: 설정 키, 설정 값
- **Outputs**: 설정 저장 확인 메시지
- **Behavior**: 로컬 설정 파일 (TOML/JSON) 읽기/쓰기

### Capability: 헬스체크 및 공통 기능 (Health & Common)
서버 헬스체크, 공통 에러 핸들링, 로깅 등 공통 인프라.

#### Feature: 헬스체크 엔드포인트
- **Description**: GET /api/v1/health로 서버 상태, 외부 서비스 연결 상태 확인
- **Inputs**: 없음
- **Outputs**: 서버 상태 JSON (status, everest_connected, ollama_connected, meta_db_connected)
- **Behavior**: Everest, Ollama, 메타 DB 연결 확인 후 상태 반환

#### Feature: 공통 에러 핸들링 및 로깅
- **Description**: 전역 예외 핸들러, 구조화된 로깅
- **Inputs**: 예외, 요청 컨텍스트
- **Outputs**: 표준 에러 응답 JSON, 로그 기록
- **Behavior**: FastAPI exception_handler로 전역 에러 처리, JSON 표준 응답 형식, 구조화된 로깅

### Capability: Docker 배포 (Deployment)
Docker Compose를 활용한 서버 컨테이너화 및 배포.

#### Feature: Dockerfile 및 Docker Compose
- **Description**: FastAPI 서버를 Docker 이미지로 빌드하고 Docker Compose로 실행
- **Inputs**: Dockerfile, docker-compose.yml
- **Outputs**: 실행 가능한 Docker 컨테이너 (FastAPI 서버)
- **Behavior**: Python 베이스 이미지, uv로 의존성 설치, uvicorn으로 서버 실행

### Capability: AI SQL/DDL 검수 (SQL Review) - Phase 2
DBA 수동 검수 전 AI가 SQL/DDL을 1차 검수하여 안티 패턴, 성능 이슈, 보안 문제를 사전 탐지.
> 상세 검수 규칙은 `.taskmaster/docs/sql-review-rules.md` 참조

#### Feature: SQL 검수 엔진
- **Description**: Ollama LLM에 검수 프롬프트와 SQL을 전달하여 검수 결과를 생성
- **Inputs**: SQL/DDL 텍스트, 프로젝트 유형 (godomall/shopby/common)
- **Outputs**: 검수 결과 리포트 (통과/경고/에러, 심각도, 수정 제안)
- **Behavior**: 프로젝트별 네이밍 규칙 적용, 공통 코딩 컨벤션 검사, DDL 변경 주의사항 검토, 구조화된 JSON 응답

#### Feature: SQL 검수 API 엔드포인트
- **Description**: POST /api/v1/review로 SQL 검수 요청
- **Inputs**: SQL 텍스트, 프로젝트 유형
- **Outputs**: 검수 결과 JSON
- **Behavior**: SQL 파싱, LLM 호출, 결과 구조화, 메타 DB에 검수 이력 저장

#### Feature: SQL 검수 CLI 명령어 (everest review)
- **Description**: SQL 파일 또는 직접 입력으로 검수 요청
- **Inputs**: SQL 파일 경로 또는 stdin
- **Outputs**: 검수 결과 리포트 (테이블 형식)
- **Behavior**: 파일 읽기 또는 stdin 입력, POST /api/v1/review 호출, 결과 테이블 출력

---

## Repository Structure

```
percona_everest/
├── backend/                     # FastAPI 백엔드 서버
│   ├── main.py                  # FastAPI 앱 엔트리포인트
│   ├── routers/                 # API 라우터
│   │   ├── __init__.py
│   │   ├── clusters.py          # /api/v1/clusters 엔드포인트
│   │   ├── review.py            # /api/v1/review 엔드포인트
│   │   ├── presets.py           # /api/v1/presets 엔드포인트
│   │   └── health.py            # /api/v1/health 엔드포인트
│   ├── services/                # 비즈니스 로직
│   │   ├── __init__.py
│   │   ├── provisioner.py       # DB 프로비저닝 오케스트레이션
│   │   ├── llm_parser.py        # LLM 자연어 파싱
│   │   ├── sql_reviewer.py      # AI SQL 검수
│   │   └── preset_manager.py    # 프리셋 관리
│   ├── clients/                 # 외부 서비스 클라이언트
│   │   ├── __init__.py
│   │   ├── everest_client.py    # Percona Everest API (JWT 자동 관리)
│   │   └── ollama_client.py     # Ollama LLM 클라이언트
│   ├── models/                  # SQLModel 모델
│   │   ├── __init__.py
│   │   ├── cluster.py           # 클러스터 DB 모델 + API 스키마
│   │   ├── request.py           # 신청 이력 DB 모델
│   │   ├── review.py            # 검수 관련 모델
│   │   └── preset.py            # 프리셋 모델
│   ├── db/                      # 메타 DB 설정
│   │   ├── __init__.py
│   │   ├── session.py           # SQLModel 세션/엔진
│   │   └── migrations/          # Alembic 마이그레이션
│   │       ├── env.py
│   │       ├── alembic.ini
│   │       └── versions/
│   ├── prompts/                 # LLM 프롬프트 템플릿
│   │   ├── parse_request.py
│   │   └── sql_review.py
│   └── config/                  # 서버 설정
│       ├── settings.py          # pydantic-settings
│       └── presets/             # 서비스별 프리셋
│           ├── godomall.yaml
│           ├── shopby.yaml
│           └── common.yaml
├── cli/                         # CLI 클라이언트 (Thin Client)
│   ├── __init__.py
│   ├── main.py                  # Typer 앱 엔트리포인트
│   ├── commands/                # CLI 명령어
│   │   ├── __init__.py
│   │   ├── create.py            # everest create
│   │   ├── cluster.py           # everest list/status/delete
│   │   ├── review.py            # everest review
│   │   ├── preset.py            # everest preset
│   │   └── config.py            # everest config
│   ├── api_client.py            # httpx 기반 API 클라이언트
│   └── output.py                # 출력 포맷팅 (Rich)
├── tests/                       # pytest 테스트
│   ├── test_backend/
│   └── test_cli/
├── docker-compose.yml
├── Dockerfile
├── pyproject.toml               # uv 프로젝트 설정
└── README.md
```

---

## Dependency Chain

### Foundation Layer (Phase 0)
No dependencies - 가장 먼저 구축.

- **프로젝트 초기 구조 설정**: uv 프로젝트 초기화, 디렉토리 생성, 의존성 설치
- **환경 설정 시스템**: pydantic-settings 기반 설정 관리
- **공통 에러 핸들링 및 로깅**: 전역 예외 핸들러, 구조화된 로깅

### Data Layer (Phase 1)
- **메타 DB 스키마 및 연결 설정**: Depends on [프로젝트 초기 구조 설정, 환경 설정 시스템]
- **YAML 프리셋 로더**: Depends on [프로젝트 초기 구조 설정, 환경 설정 시스템]

### Client Layer (Phase 2)
- **JWT 토큰 자동 관리**: Depends on [환경 설정 시스템, 공통 에러 핸들링 및 로깅]
- **Ollama 클라이언트**: Depends on [환경 설정 시스템, 공통 에러 핸들링 및 로깅]

### Service Layer (Phase 3)
- **DB 클러스터 CRUD 클라이언트**: Depends on [JWT 토큰 자동 관리]
- **자연어 파라미터 추출기**: Depends on [Ollama 클라이언트]
- **프리셋 API 엔드포인트**: Depends on [YAML 프리셋 로더]

### Orchestration Layer (Phase 4)
- **클러스터 생성 서비스**: Depends on [DB 클러스터 CRUD 클라이언트, 자연어 파라미터 추출기, YAML 프리셋 로더, 메타 DB 스키마 및 연결 설정]
- **클러스터 관리 서비스**: Depends on [DB 클러스터 CRUD 클라이언트, 메타 DB 스키마 및 연결 설정]
- **헬스체크 엔드포인트**: Depends on [JWT 토큰 자동 관리, Ollama 클라이언트, 메타 DB 스키마 및 연결 설정]

### API Layer (Phase 5)
- **클러스터 API 엔드포인트**: Depends on [클러스터 생성 서비스, 클러스터 관리 서비스]

### CLI Layer (Phase 6)
- **CLI API 클라이언트**: Depends on [환경 설정 시스템]
- **DB 생성 명령어**: Depends on [CLI API 클라이언트, 클러스터 API 엔드포인트]
- **DB 관리 명령어**: Depends on [CLI API 클라이언트, 클러스터 API 엔드포인트]
- **프리셋 명령어**: Depends on [CLI API 클라이언트, 프리셋 API 엔드포인트]
- **설정 명령어**: Depends on [CLI API 클라이언트]

### Deployment Layer (Phase 7)
- **Dockerfile 및 Docker Compose**: Depends on [클러스터 API 엔드포인트, 헬스체크 엔드포인트]

### Phase 2 Feature (Phase 8 - AI SQL 검수)
- **SQL 검수 엔진**: Depends on [Ollama 클라이언트, YAML 프리셋 로더]
- **SQL 검수 API 엔드포인트**: Depends on [SQL 검수 엔진, 메타 DB 스키마 및 연결 설정]
- **SQL 검수 CLI 명령어**: Depends on [CLI API 클라이언트, SQL 검수 API 엔드포인트]

---

## Development Phases

### Phase 0: Foundation
**Goal**: 프로젝트 기반 구조 구축

**Entry Criteria**: 빈 저장소

**Tasks**:
- [ ] 프로젝트 초기 구조 설정 (depends on: none)
  - Acceptance: uv init, 디렉토리 생성, 모든 의존성 설치, import 확인
  - Test: `uv run python -c "import fastapi; import typer; import httpx; import sqlmodel"`
- [ ] 환경 설정 시스템 (depends on: 프로젝트 초기 구조 설정)
  - Acceptance: .env에서 설정 로드, 환경변수 오버라이드 동작
  - Test: Settings 객체 생성 단위 테스트
- [ ] 공통 에러 핸들링 및 로깅 (depends on: 프로젝트 초기 구조 설정)
  - Acceptance: 전역 예외 핸들러 등록, JSON 에러 응답, 구조화된 로깅
  - Test: 의도적 예외 발생 시 표준 JSON 응답 확인

**Exit Criteria**: FastAPI 서버 기동, 설정 로드, 에러 핸들링 동작

---

### Phase 1: Data Layer
**Goal**: 메타 DB 연결 및 프리셋 시스템 구축

**Entry Criteria**: Phase 0 완료

**Tasks**:
- [ ] 메타 DB 스키마 및 연결 설정 (depends on: 환경 설정 시스템)
  - Acceptance: SQLModel 엔진 연결, Alembic 마이그레이션, cluster_requests + clusters 테이블 생성
  - Test: DB 연결 테스트, CRUD 단위 테스트
- [ ] YAML 프리셋 로더 (depends on: 환경 설정 시스템)
  - Acceptance: godomall/shopby/common YAML 로드, 서비스→namespace 매핑
  - Test: 프리셋 로드 단위 테스트, 유효하지 않은 YAML 에러 처리

**Exit Criteria**: 메타 DB CRUD 동작, 프리셋 3종 로드 성공

---

### Phase 2: Client Layer
**Goal**: 외부 서비스 (Everest, Ollama) 클라이언트 구축

**Entry Criteria**: Phase 0 완료

**Tasks**:
- [ ] JWT 토큰 자동 관리 (depends on: 환경 설정 시스템)
  - Acceptance: 토큰 발급, 캐싱, 만료 전 자동 갱신
  - Test: 토큰 발급/갱신 단위 테스트 (mock)
- [ ] Ollama 클라이언트 (depends on: 환경 설정 시스템)
  - Acceptance: Ollama chat API 호출, 응답 파싱, 타임아웃 처리
  - Test: Ollama 호출 단위 테스트 (mock)

**Exit Criteria**: Everest 토큰 발급, Ollama 응답 수신 확인

---

### Phase 3: Service Layer
**Goal**: 핵심 서비스 로직 구현

**Entry Criteria**: Phase 1, Phase 2 완료

**Tasks**:
- [ ] DB 클러스터 CRUD 클라이언트 (depends on: JWT 토큰 자동 관리)
  - Acceptance: Everest API로 클러스터 생성/조회/삭제, credentials 조회
  - Test: Everest API 호출 통합 테스트 (mock)
- [ ] 자연어 파라미터 추출기 (depends on: Ollama 클라이언트)
  - Acceptance: 자연어→JSON 파라미터 추출, 파싱 실패 시 폴백
  - Test: 다양한 자연어 입력 파싱 테스트
- [ ] 프리셋 API 엔드포인트 (depends on: YAML 프리셋 로더)
  - Acceptance: GET /api/v1/presets, GET /api/v1/presets/{service} 동작
  - Test: API 엔드포인트 테스트

**Exit Criteria**: Everest CRUD, LLM 파싱, 프리셋 API 모두 동작

---

### Phase 4: Orchestration Layer
**Goal**: 프로비저닝 워크플로우 통합

**Entry Criteria**: Phase 3 완료

**Tasks**:
- [ ] 클러스터 생성 서비스 (depends on: DB 클러스터 CRUD 클라이언트, 자연어 파라미터 추출기, YAML 프리셋 로더, 메타 DB)
  - Acceptance: 파라미터→프리셋 적용→Everest 생성→메타 DB 저장 전체 플로우
  - Test: 통합 테스트
- [ ] 클러스터 관리 서비스 (depends on: DB 클러스터 CRUD 클라이언트, 메타 DB)
  - Acceptance: 목록/상태/삭제, 메타 DB와 Everest 상태 동기화
  - Test: 통합 테스트
- [ ] 헬스체크 엔드포인트 (depends on: JWT 토큰 자동 관리, Ollama 클라이언트, 메타 DB)
  - Acceptance: GET /api/v1/health, 각 서비스 연결 상태 반환
  - Test: 헬스체크 API 테스트

**Exit Criteria**: 자연어→DB 생성→접속정보 반환까지 end-to-end 동작

---

### Phase 5: API Layer
**Goal**: 클러스터 REST API 완성

**Entry Criteria**: Phase 4 완료

**Tasks**:
- [ ] 클러스터 API 엔드포인트 (depends on: 클러스터 생성 서비스, 클러스터 관리 서비스)
  - Acceptance: POST /api/v1/clusters/parse, POST /api/v1/clusters, GET /api/v1/clusters, GET /api/v1/clusters/{name}, DELETE /api/v1/clusters/{name}
  - Test: 전체 API 엔드포인트 테스트, Swagger 문서 확인

**Exit Criteria**: 모든 REST API curl/Swagger로 동작 확인

---

### Phase 6: CLI Layer
**Goal**: CLI 클라이언트 구축

**Entry Criteria**: Phase 5 완료

**Tasks**:
- [ ] CLI API 클라이언트 (depends on: 환경 설정 시스템)
  - Acceptance: httpx로 서버 API 호출, 설정 파일에서 서버 URL 로드
  - Test: API 클라이언트 단위 테스트
- [ ] DB 생성 명령어 (depends on: CLI API 클라이언트)
  - Acceptance: `everest create "자연어"`, `everest create --service godomall --engine mysql --version 8.0`
  - Test: CLI 명령어 테스트
- [ ] DB 관리 명령어 (depends on: CLI API 클라이언트)
  - Acceptance: `everest list`, `everest status <name>`, `everest delete <name>`
  - Test: CLI 명령어 테스트
- [ ] 프리셋 명령어 (depends on: CLI API 클라이언트)
  - Acceptance: `everest preset list`, `everest preset show <service>`
  - Test: CLI 명령어 테스트
- [ ] 설정 명령어 (depends on: CLI API 클라이언트)
  - Acceptance: `everest config set everest-url <url>`
  - Test: 설정 저장/로드 테스트

**Exit Criteria**: 모든 CLI 명령어 동작, --help 출력 확인

---

### Phase 7: Deployment
**Goal**: Docker 컨테이너화 및 배포

**Entry Criteria**: Phase 5 완료

**Tasks**:
- [ ] Dockerfile 및 Docker Compose (depends on: 클러스터 API 엔드포인트, 헬스체크 엔드포인트)
  - Acceptance: docker compose up으로 서버 기동, 헬스체크 통과
  - Test: docker compose up → curl /api/v1/health 성공

**Exit Criteria**: Docker Compose로 서버 실행, 외부에서 API 접근 가능

---

### Phase 8: AI SQL 검수 (Phase 2 Feature)
**Goal**: AI SQL/DDL 자동 검수 기능 추가

**Entry Criteria**: Phase 5 완료

**Tasks**:
- [ ] SQL 검수 엔진 (depends on: Ollama 클라이언트, YAML 프리셋 로더)
  - Acceptance: SQL 텍스트→LLM 검수→구조화된 결과, 프로젝트별 규칙 적용
  - Test: 다양한 SQL 패턴 검수 테스트
- [ ] SQL 검수 API 엔드포인트 (depends on: SQL 검수 엔진, 메타 DB)
  - Acceptance: POST /api/v1/review, 검수 결과 JSON 응답, 이력 저장
  - Test: API 엔드포인트 테스트
- [ ] SQL 검수 CLI 명령어 (depends on: CLI API 클라이언트, SQL 검수 API)
  - Acceptance: `everest review <file>`, `everest review --stdin`
  - Test: CLI 명령어 테스트

**Exit Criteria**: SQL 파일 검수→결과 리포트 출력 end-to-end 동작

---

## Technology Stack

| 구성 요소 | 기술 | 버전 |
|-----------|------|------|
| 언어 | Python | 3.11+ |
| 백엔드 프레임워크 | FastAPI | 0.129.0 |
| CLI 프레임워크 | Typer | 0.23.1 |
| HTTP 클라이언트 | httpx | 0.28.1 |
| 데이터 검증 | Pydantic | 2.12.5 |
| ORM | SQLModel | latest |
| 마이그레이션 | Alembic | latest |
| MySQL 드라이버 | PyMySQL | latest |
| LLM | Ollama (llama3.1:8b) | 0.6.1 |
| 패키지 관리 | uv | latest |
| 테스트 | pytest | latest |
| 배포 | Docker Compose | latest |
| 인프라 | Percona Everest | v1.11.0 |
| 메타 DB | MySQL | 로컬 127.0.0.1:3306 |

## Data Models

### cluster_request (신청 이력)
> 네이밍 규칙: Common DB snake_case, PK=테이블명_no, FK 금지(인덱스만), COMMENT 필수

```sql
CREATE TABLE cluster_request (
    cluster_request_no BIGINT NOT NULL AUTO_INCREMENT COMMENT '신청번호',
    request_user VARCHAR(100) NOT NULL COMMENT '신청자',
    service_type VARCHAR(50) NOT NULL COMMENT '서비스(godomall/shopby/common)',
    engine_type VARCHAR(20) NOT NULL DEFAULT 'pxc' COMMENT '엔진타입',
    engine_version VARCHAR(20) NOT NULL COMMENT '엔진버전',
    cluster_name VARCHAR(100) NOT NULL COMMENT '클러스터이름',
    request_status VARCHAR(20) NOT NULL DEFAULT 'pending' COMMENT '상태(pending/creating/running/failed/deleted)',
    raw_request TEXT COMMENT '원본자연어요청',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '등록일시',
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '수정일시',
    PRIMARY KEY (cluster_request_no),
    INDEX ix_cluster_request_01 (request_user),
    INDEX ix_cluster_request_02 (service_type),
    INDEX ix_cluster_request_03 (request_status),
    INDEX ix_cluster_request_04 (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='클러스터신청이력';
```

### cluster_info (클러스터 정보)
> FK 제약조건 사용 금지 → 인덱스만 추가, 참조 무결성은 애플리케이션에서 처리

```sql
CREATE TABLE cluster_info (
    cluster_info_no BIGINT NOT NULL AUTO_INCREMENT COMMENT '클러스터정보번호',
    cluster_request_no BIGINT NOT NULL COMMENT '신청번호',
    cluster_name VARCHAR(100) NOT NULL COMMENT '클러스터이름',
    everest_namespace VARCHAR(50) NOT NULL COMMENT 'Everest네임스페이스',
    service_type VARCHAR(50) NOT NULL COMMENT '서비스(godomall/shopby/common)',
    cluster_host VARCHAR(200) COMMENT '접속호스트',
    cluster_port INT COMMENT '접속포트',
    db_username VARCHAR(100) COMMENT '접속유저',
    connection_url TEXT COMMENT '연결문자열',
    preset_applied VARCHAR(50) COMMENT '적용된프리셋',
    everest_status VARCHAR(50) NOT NULL DEFAULT 'pending' COMMENT 'Everest상태',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '등록일시',
    deleted_at DATETIME COMMENT '삭제일시',
    PRIMARY KEY (cluster_info_no),
    INDEX ix_cluster_info_01 (cluster_request_no),
    INDEX ix_cluster_info_02 (cluster_name),
    INDEX ix_cluster_info_03 (everest_namespace),
    INDEX ix_cluster_info_04 (service_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='클러스터정보';
```

---

## Risks

### Technical Risks
**Risk**: Ollama LLM(llama3.1:8b) 자연어 파싱 정확도 부족
- **Impact**: High
- **Likelihood**: Medium
- **Mitigation**: 프롬프트 엔지니어링 최적화, 파싱 실패 시 수동 입력 폴백
- **Fallback**: 더 큰 모델(llama3.1:70b) 또는 외부 LLM API 사용

**Risk**: Percona Everest API 변경/호환성 이슈
- **Impact**: High
- **Likelihood**: Low
- **Mitigation**: Everest 버전 고정 (v1.11.0), API 클라이언트에 버전 체크 추가
- **Fallback**: OpenAPI 스펙 기반 클라이언트 자동 생성

### Dependency Risks
**Risk**: Percona Everest 로컬 환경 불안정
- **Impact**: Medium
- **Likelihood**: Medium
- **Mitigation**: Everest API mock 서버로 개발/테스트 가능하게 설계
- **Fallback**: mock 모드로 전체 워크플로우 테스트

---

## Glossary
- **PXC**: Percona XtraDB Cluster - MySQL 호환 고가용성 클러스터링 솔루션
- **Everest**: Percona Everest - Kubernetes 기반 오픈소스 데이터베이스 관리 플랫폼
- **프리셋**: 서비스(고도몰/샵바이/공통)별 미리 정의된 MySQL 설정 세트
- **메타 DB**: 신청 이력 및 클러스터 정보를 관리하는 별도 MySQL 데이터베이스

## Open Questions
- 프리셋 YAML의 실제 MySQL 설정값 (사용자 제공 대기)
- Phase 2 SQL 검수의 상세 프롬프트 설계 (구현 시 결정)
- 향후 SSO 연동 시 인증 아키텍처 (Phase 4에서 결정)
