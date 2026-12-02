from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def send_provider_message(
    db: Session,
    claim_id: int,
    sender_id: int,
    recipient_id: int,
    subject: str,
    message: str
):
    """
    Send a provider ↔ billing team message for a claim.
    """

    msg = models.ProviderMessage(
        claim_id=claim_id,
        sender_id=sender_id,
        recipient_id=recipient_id,
        subject=subject,
        message=message,
        timestamp=datetime.utcnow()
    )

    db.add(msg)
    db.commit()
    db.refresh(msg)

    return msg


def list_provider_messages(db: Session, claim_id: int):
    """
    Return all provider messages for a claim.
    """

    return (
        db.query(models.ProviderMessage)
        .filter(models.ProviderMessage.claim_id == claim_id)
        .order_by(models.ProviderMessage.timestamp.asc())
        .all()
    )
