from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.quality_score import calculate_quality_score

router = APIRouter(prefix="/claim-quality-score", tags=["Claim Quality Score"])


@router.get("/{claim_id}")
def get_quality_score(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    score = calculate_quality_score(db, claim_id)
    return score
