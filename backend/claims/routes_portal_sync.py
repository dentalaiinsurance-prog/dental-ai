from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.portal_sync import save_portal_info, log_portal_sync, list_portal_sync_logs

router = APIRouter(prefix="/portal-sync", tags=["Insurance Portal Sync"])


@router.post("/save-portal")
def save_portal(
    clinic_id: int,
    portal_name: str,
    username: str,
    password: str,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    portal = save_portal_info(
        db=db,
        clinic_id=clinic_id,
        portal_name=portal_name,
        username=username,
        password=password
    )

    return portal


@router.post("/{claim_id}/log")
def log_sync(
    claim_id: int,
    portal_name: str,
    portal_status: str,
    portal_reference: str = "",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    sync = log_portal_sync(
        db=db,
        claim_id=claim_id,
        user_id=user.id,
        portal_name=portal_name,
        portal_status=portal_status,
        portal_reference=portal_reference
    )

    return sync


@router.get("/{claim_id}")
def get_sync_logs(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    logs = list_portal_sync_logs(db, claim_id)
    return logs
