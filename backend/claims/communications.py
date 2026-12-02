from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def log_communication(
    db: Session,
    claim_id: int,
    user_id: int,
    method: str,
    summary: str,
    details: str = ""
):
    """
    Log a communication event for a claim.
    method: "phone", "email", "portal", "provider", "patient"
    """

    comm = models.ClaimCommunication(
        claim_id=claim_id,
        user_id=user_id,
        method=method,
        summary=summary,
        details=details,
        timestamp=datetime.utcnow()
    )

    db.add(comm)
    db.commit()
    db.refresh(comm)

    return comm


def list_communications(db: Session, claim_id: int):
    """
    Return all communication logs for a claim.
    """

    return (
        db.query(models.ClaimCommunication)
        .filter(models.ClaimCommunication.claim_id == claim_id)
        .order_by(models.ClaimCommunication.timestamp.asc())
        .all()
    )
