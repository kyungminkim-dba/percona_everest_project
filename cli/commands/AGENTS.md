<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# commands

## Purpose
CLI 명령어 정의 모듈. Typer 서브커맨드로 DB 프로비저닝 작업(생성, 조회, 삭제, 자연어 요청 등)을 구현한다.

## Key Files

| File | Description |
|------|-------------|
| `__init__.py` | 패키지 초기화 (구현 예정) |

## For AI Agents

### Working In This Directory
- 각 명령어 파일은 `typer.Typer()` 서브앱으로 정의
- 메인 CLI 앱에서 `app.add_typer()` 로 등록
- `Rich` 라이브러리로 테이블, 패널, 상태 표시 등 출력 포매팅
- backend API 호출은 `httpx` 사용

### Testing Requirements
- `typer.testing.CliRunner` 로 명령어 실행 테스트
- 출력 내용 검증 (`result.output` 확인)
- API 호출 mock 필수

### Common Patterns
- `@app.command()` 데코레이터로 명령어 등록
- `typer.Option(help="...")` 으로 도움말 제공
- `rich.table.Table` 로 결과 표시

## Dependencies

### Internal
- `backend.config.settings` - API 서버 URL 등

### External
- `typer` - CLI 프레임워크
- `rich` - 터미널 포매팅
- `httpx` - HTTP 클라이언트

<!-- MANUAL: -->
