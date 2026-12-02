from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.status_history import add_status_history, get_status_history

router = APIRouter(prefix="/claim-status-history", tags=["Claim Status History"])


@router.get("/{claim_id}")
def fetch_status_history(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    history = get_status_history(db, claim_id)
    return history


@router.post("/{claim_id}/add")
def add_history_record(
    claim_id: int,
    old_status: str,
    new_status: str,
    note: str = "",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    record = add_status_history(
        db=db,
        claim_id=claim_id,
        old_status=old_status,
        new_status=new_status,
        changed_by=user.id,
        note=note
    )

    return record
