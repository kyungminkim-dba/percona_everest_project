<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# models

## Purpose
Pydantic 및 SQLModel 데이터 모델 정의 모듈. API 요청/응답 스키마와 DB 테이블 모델을 정의한다.

## Key Files

| File | Description |
|------|-------------|
| `__init__.py` | 패키지 초기화 (구현 예정) |

## For AI Agents

### Working In This Directory
- API 스키마: `pydantic.BaseModel` 상속
- DB 모델: `sqlmodel.SQLModel` 상속 (`table=True`)
- 요청/응답 모델을 별도 클래스로 분리 (CreateRequest, Response, UpdateRequest 등)
- 모든 모델에 한국어 `Field(description=...)` 제공 권장

### Testing Requirements
- 모델 유효성 검증 테스트 (필수 필드 누락, 타입 불일치 등)
- JSON 직렬화/역직렬화 확인

### Common Patterns
- `SQLModel` 테이블 모델 + Pydantic 스키마 모델 분리
- `Field(...)` 로 제약조건 및 설명 정의
- `model_config = ConfigDict(...)` 로 모델 설정

## Dependencies

### Internal
- `backend.db` - DB 엔진/세션과 연계

### External
- `pydantic` - 데이터 검증
- `sqlmodel` - ORM 모델

<!-- MANUAL: -->
