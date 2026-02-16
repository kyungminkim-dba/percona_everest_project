"""로깅 시스템 테스트."""

import json
import logging

from backend.config.logging_config import JsonFormatter, setup_logging


class TestLogging:
    """로깅 설정 테스트."""

    def test_json_format_output(self):
        """로깅 설정 후 JSON 포맷 출력 확인."""
        setup_logging("DEBUG")
        logger = logging.getLogger("test.json_format")

        formatter = JsonFormatter()
        record = logger.makeRecord(
            name="test.json_format",
            level=logging.INFO,
            fn="",
            lno=0,
            msg="테스트 메시지",
            args=(),
            exc_info=None,
        )
        output = formatter.format(record)
        parsed = json.loads(output)

        assert parsed["level"] == "INFO"
        assert parsed["logger"] == "test.json_format"
        assert parsed["message"] == "테스트 메시지"
        assert "timestamp" in parsed

    def test_log_level_change(self):
        """로그 레벨 변경 동작 확인."""
        setup_logging("WARNING")
        root = logging.getLogger()
        assert root.level == logging.WARNING

        setup_logging("DEBUG")
        assert root.level == logging.DEBUG

    def test_exception_logging(self):
        """예외 정보가 JSON에 포함되는지 확인."""
        formatter = JsonFormatter()
        logger = logging.getLogger("test.exception")

        try:
            raise ValueError("테스트 에러")
        except ValueError:
            import sys

            record = logger.makeRecord(
                name="test.exception",
                level=logging.ERROR,
                fn="",
                lno=0,
                msg="에러 발생",
                args=(),
                exc_info=sys.exc_info(),
            )

        output = formatter.format(record)
        parsed = json.loads(output)

        assert "exception" in parsed
        assert "ValueError" in parsed["exception"]
