from fastapi import Request

def get_tenant_id(request: Request):
    """
    Extract tenant ID from:
    - subdomain (tenant.myapp.com)
    - header (X-Tenant-ID)
    - JWT token
    """
    if "X-Tenant-ID" in request.headers:
        return request.headers["X-Tenant-ID"]

    if request.state.user:
        return request.state.user.tenant_id

    host = request.headers.get("host", "")
    if "." in host:
        return host.split(".")[0]  # subdomain = tenant

    return None
