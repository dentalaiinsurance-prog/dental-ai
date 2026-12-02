from sqlalchemy import create_engine
from contextvars import ContextVar

current_tenant = ContextVar("current_tenant", default=None)

def get_engine_for_tenant(tenant_id):
    return create_engine(f"postgresql://user:pass@db/{tenant_id}_db")

def set_tenant(tenant_id):
    current_tenant.set(tenant_id)

def get_engine():
    tenant_id = current_tenant.get()
    return get_engine_for_tenant(tenant_id)
