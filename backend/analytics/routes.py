from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.auth.jwt import get_current_user
from backend.analytics.schemas import AnalyticsResponse
from backend.analytics.service import compute_clinic_analytics

router = APIRouter(prefix="/analytics", tags=["Analytics"])


# ============================
# CLINIC ANALYTICS
# ============================
@router.get("/clinic", response_model=AnalyticsResponse)
def clinic_analytics(user=Depends(get_current_user), db: Session = Depends(get_db)):
    if user.active_clinic_id is None:
        raise HTTPException(status_code=400, detail="No active clinic selected")

    data = compute_clinic_analytics(user.active_clinic_id, db)
    return data
