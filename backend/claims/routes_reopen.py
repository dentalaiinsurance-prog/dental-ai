from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.reopen import (
    reopen_claim,
    resubmit_claim,
    list_reopen_history,
    list_resubmit_history
)

router = APIRouter(prefix="/claim-reopen", tags=["Claim Reopen & Resubmit"])


@router.post("/{claim_id}/reopen")
def reopen(
    claim_id: int,
    reason: str,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    record = reopen_claim(
        db=db,
        claim_id=claim_id,
        user_id=user.id,
        reason=reason
    )

    return record


@router.post("/{claim_id}/resubmit")
def resubmit(
    claim_id: int,
    reason: str,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    record = resubmit_claim(
        db=db,
        claim_id=claim_id,
        user_id=user.id,
        reason=reason
    )

    return record


@router.get("/{claim_id}/history/reopen")
def get_reopen_history(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    history = list_reopen_history(db, claim_id)
    return history


@router.get("/{claim_id}/history/resubmit")
def get_resubmit_history(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    history = list_resubmit_history(db, claim_id)
    return history
