from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def add_flag(
    db: Session,
    claim_id: int,
    user_id: int,
    flag_type: str,
    description: str = ""
):
    """
    Add a flag to a claim.
    flag_type examples:
    - high_priority
    - missing_docs
    - appeal_needed
    - provider_question
    - insurance_followup
    - fraud_check
    """

    flag = models.ClaimFlag(
        claim_id=claim_id,
        user_id=user_id,
        flag_type=flag_type,
        description=description,
        timestamp=datetime.utcnow()
    )

    db.add(flag)
    db.commit()
    db.refresh(flag)

    return flag


def remove_flag(db: Session, flag_id: int):
    """
    Remove a flag from a claim.
    """

    flag = db.query(models.ClaimFlag).filter(models.ClaimFlag.id == flag_id).first()

    if not flag:
        return None

    db.delete(flag)
    db.commit()

    return True


def list_flags(db: Session, claim_id: int):
    """
    Return all flags for a claim.
    """

    return (
        db.query(models.ClaimFlag)
        .filter(models.ClaimFlag.claim_id == claim_id)
        .order_by(models.ClaimFlag.timestamp.asc())
        .all()
    )
