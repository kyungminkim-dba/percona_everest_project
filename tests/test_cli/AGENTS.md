<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# test_cli

## Purpose
CLI 모듈에 대한 테스트. Typer 명령어의 입출력 및 동작을 검증한다.

## Key Files

| File | Description |
|------|-------------|
| `__init__.py` | 패키지 초기화 (테스트 구현 예정) |

## For AI Agents

### Working In This Directory
- `typer.testing.CliRunner` 를 사용하여 CLI 명령어 테스트
- `result = runner.invoke(app, ["command", "--option", "value"])` 패턴
- `result.exit_code`, `result.output` 으로 결과 검증
- backend API 호출은 `httpx` mock 또는 `respx` 사용

### Testing Requirements
- 각 CLI 명령어에 대한 정상/에러 시나리오 테스트
- 출력 포맷 검증 (Rich 출력 포함)

### Common Patterns
- `CliRunner` + `invoke()` 패턴
- `monkeypatch` 또는 `unittest.mock.patch` 로 외부 의존성 mock

## Dependencies

### Internal
- `cli.commands` - 테스트 대상 CLI 명령어

### External
- `pytest` - 테스트 프레임워크
- `typer.testing` - CLI 테스트 러너

<!-- MANUAL: -->
