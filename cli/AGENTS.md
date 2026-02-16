<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# cli

## Purpose
Typer 기반 CLI 인터페이스. 사용자가 터미널에서 자연어 또는 구조화된 명령으로 DB 프로비저닝 작업을 수행할 수 있게 한다. Rich 라이브러리를 통해 터미널 출력을 포매팅한다.

## Key Files

| File | Description |
|------|-------------|
| `__init__.py` | 패키지 초기화 |

## Subdirectories

| Directory | Purpose |
|-----------|---------|
| `commands/` | CLI 명령어 모듈 (see `commands/AGENTS.md`) |

## For AI Agents

### Working In This Directory
- Typer 앱 구조를 따라 명령어 그룹 및 서브커맨드 정의
- `Rich` 라이브러리로 테이블, 패널, 프로그레스 바 등 터미널 UI 구성
- backend API 호출 시 `httpx` 비동기 클라이언트 사용

### Testing Requirements
- `tests/test_cli/` 에서 테스트 작성
- Typer `CliRunner` 를 사용하여 CLI 명령어 테스트

### Common Patterns
- `typer.Typer()` 앱 인스턴스에 명령어 등록
- `typer.Option()` / `typer.Argument()` 로 파라미터 정의
- `rich.console.Console()` 로 포매팅된 출력

## Dependencies

### Internal
- `backend.config.settings` - 서버 URL 등 설정 참조 가능

### External
- `typer` - CLI 프레임워크
- `rich` - 터미널 포매팅
- `httpx` - HTTP 클라이언트

<!-- MANUAL: -->
