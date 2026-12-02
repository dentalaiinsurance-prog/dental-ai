from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.auth.jwt import get_current_user
from backend.provider_analytics.schemas import ProviderAnalyticsResponse
from backend.provider_analytics.service import compute_provider_analytics

router = APIRouter(prefix="/provider-analytics", tags=["Provider Analytics"])


@router.get("/{provider_id}", response_model=ProviderAnalyticsResponse)
def provider_analytics(provider_id: int, user=Depends(get_current_user), db: Session = Depends(get_db)):
    data = compute_provider_analytics(provider_id, db)

    if not data:
        raise HTTPException(status_code=404, detail="Provider not found")

    return data
