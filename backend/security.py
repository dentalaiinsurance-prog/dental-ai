import time
import hmac
import hashlib
from fastapi import Request, HTTPException
from fastapi.security import APIKeyHeader
from starlette.middleware.base import BaseHTTPMiddleware
from typing import List

from logging_config import get_logger

logger = get_logger("security")

# ============================================================
# CONFIG
# ============================================================

API_KEY = "supersecretkey123"  # replace in production
API_KEY_HEADER = APIKeyHeader(name="X-API-Key", auto_error=False)

ALLOWED_IPS: List[str] = [
    "127.0.0.1",
    "localhost",
]

DENIED_IPS: List[str] = []

RATE_LIMIT_WINDOW = 10  # seconds
RATE_LIMIT_MAX = 20     # requests per window

rate_limit_cache = {}


# ============================================================
# API KEY VALIDATION
# ============================================================

async def validate_api_key(request: Request):
    api_key = request.headers.get("X-API-Key")
    if api_key != API_KEY:
        logger.warning(f"Invalid API key from {request.client.host}")
        raise HTTPException(status_code=401, detail="Invalid API key")


# ============================================================
# IP FILTERING
# ============================================================

async def validate_ip(request: Request):
    ip = request.client.host

    if ip in DENIED_IPS:
        logger.warning(f"Denied IP attempted access: {ip}")
        raise HTTPException(status_code=403, detail="IP blocked")

    if ALLOWED_IPS and ip not in ALLOWED_IPS:
        logger.warning(f"Unauthorized IP attempted access: {ip}")
        raise HTTPException(status_code=403, detail="IP not allowed")


# ============================================================
# RATE LIMITING
# ============================================================

async def rate_limit(request: Request):
    ip = request.client.host
    now = time.time()

    if ip not in rate_limit_cache:
        rate_limit_cache[ip] = []

    # Remove old timestamps
    rate_limit_cache[ip] = [
        ts for ts in rate_limit_cache[ip]
        if now - ts < RATE_LIMIT_WINDOW
    ]

    # Check limit
    if len(rate_limit_cache[ip]) >= RATE_LIMIT_MAX:
        logger.warning(f"Rate limit exceeded for IP: {ip}")
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    # Add new timestamp
    rate_limit_cache[ip].append(now)


# ============================================================
# REQUEST SIGNATURE VALIDATION
# ============================================================

async def validate_signature(request: Request):
    signature = request.headers.get("X-Signature")
    timestamp = request.headers.get("X-Timestamp")

    if not signature or not timestamp:
        raise HTTPException(status_code=400, detail="Missing signature headers")

    body = await request.body()
    message = f"{timestamp}:{body.decode()}".encode()

    expected_signature = hmac.new(
        API_KEY.encode(),
        message,
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(signature, expected_signature):
        logger.warning("Invalid request signature")
        raise HTTPException(status_code=401, detail="Invalid signature")


# ============================================================
# SECURITY MIDDLEWARE
# ============================================================

class SecurityMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):

        # 1. Validate IP
        await validate_ip(request)

        # 2. Validate API key
        await validate_api_key(request)

        # 3. Rate limit
        await rate_limit(request)

        # 4. Validate signature
        await validate_signature(request)

        # Continue request
        return await call_next(request)
