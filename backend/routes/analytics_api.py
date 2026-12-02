from fastapi import APIRouter
from analytics.analytics_engine import analytics_engine

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/denials")
def get_denial_dashboard():
    return {
        "status": "success",
        "summary": analytics_engine.denial_summary()
    }


@router.get("/underpayments")
def get_underpayment_dashboard():
    return {
        "status": "success",
        "summary": analytics_engine.underpayment_summary()
    }
