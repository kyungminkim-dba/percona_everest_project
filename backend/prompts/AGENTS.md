<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-02-16 | Updated: 2026-02-16 -->

# prompts

## Purpose
LLM 프롬프트 템플릿 관리 모듈. Ollama에 전달할 시스템 프롬프트와 사용자 프롬프트 템플릿을 정의하여 자연어 명령을 구조화된 DB 프로비저닝 요청으로 변환한다.

## Key Files

| File | Description |
|------|-------------|
| `__init__.py` | 패키지 초기화 (구현 예정) |

## For AI Agents

### Working In This Directory
- 시스템 프롬프트: LLM의 역할 및 출력 형식 지정
- 사용자 프롬프트 템플릿: 자연어 입력을 구조화된 JSON 응답으로 변환
- 프롬프트 버전 관리 고려
- f-string 또는 `str.format()` 으로 동적 변수 삽입

### Testing Requirements
- 프롬프트 템플릿의 변수 치환 테스트
- LLM 응답 파싱 테스트 (mock 활용)

### Common Patterns
- 상수 문자열로 프롬프트 정의
- 프롬프트 빌더 함수 패턴

## Dependencies

### Internal
- `backend.services` - 서비스 레이어에서 프롬프트 호출
- `backend.models` - 출력 스키마 참조

### External
- 없음 (순수 Python 문자열 처리)

<!-- MANUAL: -->
