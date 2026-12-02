from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.appeals import create_appeal, update_appeal_status, list_appeals

router = APIRouter(prefix="/claim-appeals", tags=["Claim Appeals"])


@router.post("/{claim_id}/create")
def create_claim_appeal(
    claim_id: int,
    reason: str,
    narrative: str = "",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    appeal = create_appeal(
        db=db,
        claim_id=claim_id,
        created_by=user.id,
        reason=reason,
        narrative=narrative
    )

    return appeal


@router.post("/update/{appeal_id}")
def update_appeal(
    appeal_id: int,
    new_status: str,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    appeal = update_appeal_status(db, appeal_id, new_status)

    if not appeal:
        raise HTTPException(status_code=404, detail="Appeal not found")

    return appeal


@router.get("/{claim_id}")
def get_claim_appeals(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    appeals = list_appeals(db, claim_id)
    return appeals
