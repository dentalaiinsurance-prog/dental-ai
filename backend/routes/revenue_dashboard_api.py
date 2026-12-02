from fastapi import APIRouter

from backend.services.revenue_dashboard import (
    get_dashboard_metrics
)

router = APIRouter(
    prefix="/dashboard",
    tags=["Revenue Dashboard"]
)


@router.get("/revenue")
def revenue_dashboard():

    return {
        "success": True,
        "metrics":
            get_dashboard_metrics()
    }