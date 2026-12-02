from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.communications import log_communication, list_communications

router = APIRouter(prefix="/claim-communications", tags=["Claim Communications"])


@router.post("/{claim_id}/log")
def log_claim_communication(
    claim_id: int,
    method: str,
    summary: str,
    details: str = "",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    comm = log_communication(
        db=db,
        claim_id=claim_id,
        user_id=user.id,
        method=method,
        summary=summary,
        details=details
    )

    return comm


@router.get("/{claim_id}")
def get_claim_communications(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    communications = list_communications(db, claim_id)
    return communications
