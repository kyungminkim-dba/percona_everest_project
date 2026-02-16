<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# services

## Purpose
비즈니스 로직 서비스 레이어. 라우터로부터 요청을 받아 클라이언트(Everest API, Ollama)와 DB를 조합하여 핵심 기능을 수행한다.

## Key Files

| File | Description |
|------|-------------|
| `__init__.py` | 패키지 초기화 (구현 예정) |

## For AI Agents

### Working In This Directory
- 각 서비스는 하나의 도메인 책임을 담당
- 서비스 함수는 `async def` 로 정의하여 비동기 처리
- DB 세션과 클라이언트를 파라미터로 주입받는 패턴
- 트랜잭션 관리는 서비스 레이어에서 수행

### Testing Requirements
- 서비스 함수 단위 테스트 (클라이언트 및 DB mock)
- 통합 테스트: 라우터 → 서비스 → 클라이언트 흐름

### Common Patterns
- 함수 기반 서비스 (클래스 불필요 시 함수 우선)
- 에러 발생 시 `HTTPException` 또는 커스텀 예외 raise
- 로깅: `logging.getLogger(__name__)` 패턴

## Dependencies

### Internal
- `backend.clients` - 외부 API 호출
- `backend.models` - 데이터 모델
- `backend.db` - DB 세션
- `backend.prompts` - LLM 프롬프트

### External
- `sqlmodel` - DB 쿼리

<!-- MANUAL: -->
