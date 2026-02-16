<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# clients

## Purpose
외부 서비스 HTTP 클라이언트 모듈. Percona Everest API와 Ollama LLM 서버에 대한 통신을 담당한다.

## Key Files

| File | Description |
|------|-------------|
| `__init__.py` | 패키지 초기화 (구현 예정) |

## For AI Agents

### Working In This Directory
- `httpx.AsyncClient` 를 사용하여 비동기 HTTP 클라이언트 구현
- Everest API 클라이언트: 인증, DB 인스턴스 CRUD, 클러스터 관리
- Ollama 클라이언트: 자연어 → 구조화된 명령 변환
- 각 클라이언트는 독립 클래스로 분리하고, 설정은 `backend.config.settings`에서 주입

### Testing Requirements
- `httpx` mock 또는 `respx` 라이브러리로 외부 API 응답 모킹
- 인증 실패, 네트워크 오류 등 에지 케이스 테스트 필수

### Common Patterns
- `httpx.AsyncClient` 컨텍스트 매니저 패턴
- 재시도 로직 및 타임아웃 설정
- 응답을 Pydantic 모델로 파싱

## Dependencies

### Internal
- `backend.config.settings` - API URL, 인증 정보
- `backend.models` - 응답 데이터 모델

### External
- `httpx` - 비동기 HTTP 클라이언트
- `ollama` - Ollama Python SDK

<!-- MANUAL: -->
