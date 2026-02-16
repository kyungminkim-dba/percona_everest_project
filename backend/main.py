"""FastAPI 애플리케이션 엔트리포인트."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from backend.config.logging_config import RequestLoggingMiddleware, setup_logging
from backend.config.settings import get_settings

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """애플리케이션 라이프사이클 관리."""
    settings = get_settings()
    setup_logging(settings.LOG_LEVEL)
    logger.info("애플리케이션 시작")
    yield
    logger.info("애플리케이션 종료")


app = FastAPI(
    title="Percona Everest Provisioner",
    version="0.1.0",
    description="Percona Everest DB 프로비저닝 자동화 API",
    lifespan=lifespan,
)

app.add_middleware(RequestLoggingMiddleware)


# --- 전역 예외 핸들러 ---


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """HTTPException 표준 JSON 에러 응답."""
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": {"code": exc.status_code, "message": exc.detail}},
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """요청 검증 에러 → 422 상세 응답."""
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "code": 422,
                "message": "요청 검증 실패",
                "details": exc.errors(),
            }
        },
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """처리되지 않은 예외 → 500 응답."""
    logger.exception("처리되지 않은 예외 발생")
    return JSONResponse(
        status_code=500,
        content={"error": {"code": 500, "message": "Internal Server Error"}},
    )


# --- 라우트 ---

settings = get_settings()


@app.get(f"{settings.API_PREFIX}/health")
async def health_check():
    """헬스체크 엔드포인트."""
    return {"status": "ok"}
