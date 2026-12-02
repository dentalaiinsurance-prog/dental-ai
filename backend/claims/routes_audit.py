from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.audit import log_audit_event, list_audit_events

router = APIRouter(prefix="/claim-audit", tags=["Claim Audit Log"])


@router.post("/{claim_id}/log")
def log_claim_audit(
    claim_id: int,
    action: str,
    field: str = "",
    old_value: str = "",
    new_value: str = "",
    description: str = "",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    audit = log_audit_event(
        db=db,
        claim_id=claim_id,
        user_id=user.id,
        action=action,
        field=field,
        old_value=old_value,
        new_value=new_value,
        description=description
    )

    return audit


@router.get("/{claim_id}")
def get_claim_audit_log(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    audit_log = list_audit_events(db, claim_id)
    return audit_log
