from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.timeline import get_claim_timeline, add_timeline_event

router = APIRouter(prefix="/claim-timeline", tags=["Claim Timeline"])


@router.get("/{claim_id}")
def fetch_claim_timeline(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    timeline = get_claim_timeline(db, claim_id)
    return timeline


@router.post("/{claim_id}/add")
def add_event(
    claim_id: int,
    event_type: str,
    description: str,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    event = add_timeline_event(db, claim_id, event_type, description)
    return event
