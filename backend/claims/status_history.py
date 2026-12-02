from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def add_status_history(
    db: Session,
    claim_id: int,
    old_status: str,
    new_status: str,
    changed_by: int,
    note: str = ""
):
    """
    Add a status history record for a claim.
    """

    history = models.ClaimStatusHistory(
        claim_id=claim_id,
        old_status=old_status,
        new_status=new_status,
        changed_by=changed_by,
        note=note,
        timestamp=datetime.utcnow()
    )

    db.add(history)
    db.commit()
    db.refresh(history)

    return history


def get_status_history(db: Session, claim_id: int):
    """
    Return all status history records for a claim.
    """

    return (
        db.query(models.ClaimStatusHistory)
        .filter(models.ClaimStatusHistory.claim_id == claim_id)
        .order_by(models.ClaimStatusHistory.timestamp.asc())
        .all()
    )
