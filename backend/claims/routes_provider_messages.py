from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.provider_messages import send_provider_message, list_provider_messages

router = APIRouter(prefix="/provider-messages", tags=["Provider Messages"])


@router.post("/{claim_id}/send")
def send_message(
    claim_id: int,
    recipient_id: int,
    subject: str,
    message: str,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    msg = send_provider_message(
        db=db,
        claim_id=claim_id,
        sender_id=user.id,
        recipient_id=recipient_id,
        subject=subject,
        message=message
    )

    return msg


@router.get("/{claim_id}")
def get_messages(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    messages = list_provider_messages(db, claim_id)
    return messages
