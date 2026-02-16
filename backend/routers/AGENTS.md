<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# routers

## Purpose
FastAPI 라우터 모듈. API 엔드포인트를 기능별로 분리하여 정의하고, 서비스 레이어에 요청을 위임한다.

## Key Files

| File | Description |
|------|-------------|
| `__init__.py` | 패키지 초기화 (구현 예정) |

## For AI Agents

### Working In This Directory
- `APIRouter(prefix=..., tags=[...])` 로 라우터 생성
- 각 라우터 파일은 하나의 도메인/기능에 대응
- `main.py`에서 `app.include_router()` 로 등록
- 라우터는 비즈니스 로직을 포함하지 않고 `services` 레이어에 위임

### Testing Requirements
- `TestClient` 를 통한 엔드포인트 통합 테스트
- 요청 유효성 검증 (422 에러) 테스트
- 인증/인가 테스트

### Common Patterns
- `APIRouter` + `Depends()` 의존성 주입
- 응답 모델 지정: `response_model=ResponseSchema`
- 에러는 `HTTPException` raise

## Dependencies

### Internal
- `backend.services` - 비즈니스 로직
- `backend.models` - 요청/응답 스키마
- `backend.db` - DB 세션 의존성

### External
- `fastapi` - 라우터, 의존성 주입

<!-- MANUAL: -->
