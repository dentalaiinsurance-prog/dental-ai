from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def reopen_claim(
    db: Session,
    claim_id: int,
    user_id: int,
    reason: str
):
    """
    Reopen a closed claim.
    """

    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        return None

    reopen_record = models.ClaimReopenHistory(
        claim_id=claim_id,
        user_id=user_id,
        reason=reason,
        timestamp=datetime.utcnow()
    )

    claim.status = "reopened"
    claim.updated_at = datetime.utcnow()

    db.add(reopen_record)
    db.commit()
    db.refresh(reopen_record)
    db.refresh(claim)

    return reopen_record


def resubmit_claim(
    db: Session,
    claim_id: int,
    user_id: int,
    reason: str
):
    """
    Resubmit a claim.
    """

    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        return None

    resubmit_record = models.ClaimResubmitHistory(
        claim_id=claim_id,
        user_id=user_id,
        reason=reason,
        timestamp=datetime.utcnow()
    )

    claim.status = "resubmitted"
    claim.resubmit_count += 1
    claim.updated_at = datetime.utcnow()

    db.add(resubmit_record)
    db.commit()
    db.refresh(resubmit_record)
    db.refresh(claim)

    return resubmit_record


def list_reopen_history(db: Session, claim_id: int):
    return (
        db.query(models.ClaimReopenHistory)
        .filter(models.ClaimReopenHistory.claim_id == claim_id)
        .order_by(models.ClaimReopenHistory.timestamp.asc())
        .all()
    )


def list_resubmit_history(db: Session, claim_id: int):
    return (
        db.query(models.ClaimResubmitHistory)
        .filter(models.ClaimResubmitHistory.claim_id == claim_id)
        .order_by(models.ClaimResubmitHistory.timestamp.asc())
        .all()
    )
