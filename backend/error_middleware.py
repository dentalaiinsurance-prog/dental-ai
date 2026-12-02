import uuid
import traceback
from fastapi import Request, Response
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

from logging_config import get_logger

logger = get_logger("errors")


class ErrorMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        correlation_id = str(uuid.uuid4())

        try:
            # Attach correlation ID to request state
            request.state.correlation_id = correlation_id

            # Process request
            response = await call_next(request)

            # Add correlation ID to response headers
            response.headers["X-Correlation-ID"] = correlation_id
            return response

        except Exception as exc:
            # Log full error details
            logger.error({
                "correlation_id": correlation_id,
                "path": request.url.path,
                "method": request.method,
                "error": str(exc),
                "traceback": traceback.format_exc(),
            })

            # Return structured JSON error response
            return JSONResponse(
                status_code=500,
                content={
                    "status": "error",
                    "correlation_id": correlation_id,
                    "message": "An unexpected error occurred.",
                }
            )
