<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# db

## Purpose
SQLModel 기반 데이터베이스 연결 및 세션 관리 모듈. MySQL(PyMySQL) 메타 DB와의 연결을 관리하고, Alembic 마이그레이션을 지원한다.

## Key Files

| File | Description |
|------|-------------|
| `__init__.py` | 패키지 초기화 (구현 예정) |

## For AI Agents

### Working In This Directory
- `SQLModel`의 `create_engine()` + `Session`으로 DB 연결 구성
- 엔진 URL: `mysql+pymysql://{user}:{password}@{host}:{port}/{db_name}` 형식
- FastAPI 의존성 주입으로 `Session` 제공 (`Depends(get_session)`)
- Alembic으로 스키마 마이그레이션 관리

### Testing Requirements
- 테스트용 인메모리 SQLite 또는 별도 테스트 DB 사용
- `Session` fixture로 트랜잭션 롤백 패턴 권장

### Common Patterns
- `get_session()` 제너레이터를 FastAPI `Depends`에 주입
- `engine` 싱글톤 패턴

## Dependencies

### Internal
- `backend.config.settings` - DB 접속 정보 (META_DB_*)

### External
- `sqlmodel` - ORM (SQLAlchemy + Pydantic)
- `pymysql` - MySQL 드라이버
- `alembic` - DB 마이그레이션

<!-- MANUAL: -->
