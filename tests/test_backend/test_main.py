"""FastAPI 앱 테스트."""

from fastapi.testclient import TestClient


class TestHealthCheck:
    """헬스체크 엔드포인트 테스트."""

    def test_health_returns_ok(self, client):
        """GET /api/v1/health → 200 응답 확인."""
        response = client.get("/api/v1/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}


class TestExceptionHandlers:
    """전역 예외 핸들러 테스트."""

    def test_not_found_returns_json_error(self, client):
        """존재하지 않는 경로 → 404 표준 JSON 에러 확인."""
        response = client.get("/api/v1/nonexistent")
        assert response.status_code == 404
        data = response.json()
        assert data["error"]["code"] == 404

    def test_internal_error_returns_500(self):
        """의도적 예외 → 500 표준 JSON 에러 확인."""
        from backend.config.settings import get_settings

        get_settings.cache_clear()

        from backend.main import app

        @app.get("/api/v1/_test_error")
        async def raise_error():
            raise RuntimeError("의도적 테스트 에러")

        # raise_server_exceptions=False로 TestClient가 예외를 던지지 않게 함
        with TestClient(app, raise_server_exceptions=False) as c:
            response = c.get("/api/v1/_test_error")
            assert response.status_code == 500
            data = response.json()
            assert data["error"]["code"] == 500
            assert data["error"]["message"] == "Internal Server Error"
