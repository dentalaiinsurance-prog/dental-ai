from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from core.tenant_manager import get_tenant_id
from db.tenant_router import set_tenant

class TenantMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        tenant_id = get_tenant_id(request)
        set_tenant(tenant_id)
        response = await call_next(request)
        return response
