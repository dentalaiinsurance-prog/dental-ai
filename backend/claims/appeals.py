from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def create_appeal(
    db: Session,
    claim_id: int,
    created_by: int,
    reason: str,
    narrative: str = ""
):
    """
    Create an appeal record for a claim.
    """

    appeal = models.ClaimAppeal(
        claim_id=claim_id,
        created_by=created_by,
        reason=reason,
        narrative=narrative,
        status="submitted",
        timestamp=datetime.utcnow()
    )

    db.add(appeal)
    db.commit()
    db.refresh(appeal)

    return appeal


def update_appeal_status(
    db: Session,
    appeal_id: int,
    new_status: str
):
    """
    Update the status of an appeal.
    """

    appeal = db.query(models.ClaimAppeal).filter(models.ClaimAppeal.id == appeal_id).first()

    if not appeal:
        return None

    appeal.status = new_status
    appeal.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(appeal)

    return appeal


def list_appeals(db: Session, claim_id: int):
    """
    Return all appeals for a claim.
    """

    return (
        db.query(models.ClaimAppeal)
        .filter(models.ClaimAppeal.claim_id == claim_id)
        .order_by(models.ClaimAppeal.timestamp.asc())
        .all()
    )
