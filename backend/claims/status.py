from datetime import datetime
from backend.db import models
from sqlalchemy.orm import Session


VALID_STATUSES = [
    "submitted",
    "in_review",
    "paid",
    "partially_paid",
    "denied",
    "underpaid",
    "appeal_submitted",
    "appeal_approved"
]


def update_claim_status(db: Session, claim: models.Claim, new_status: str):
    if new_status not in VALID_STATUSES:
        raise ValueError("Invalid claim status")

    claim.status = new_status

    # Add status history record
    history = models.ClaimStatusHistory(
        claim_id=claim.id,
        status=new_status,
        timestamp=datetime.utcnow()
    )

    db.add(history)
    db.commit()
    db.refresh(claim)

    return claim
