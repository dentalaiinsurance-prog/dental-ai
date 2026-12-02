from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def add_timeline_event(db: Session, claim_id: int, event_type: str, description: str):
    """
    Add a timeline event to a claim.
    """
    event = models.ClaimTimeline(
        claim_id=claim_id,
        event_type=event_type,
        description=description,
        timestamp=datetime.utcnow()
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event


def get_claim_timeline(db: Session, claim_id: int):
    """
    Return all timeline events for a claim, sorted by time.
    """
    return (
        db.query(models.ClaimTimeline)
        .filter(models.ClaimTimeline.claim_id == claim_id)
        .order_by(models.ClaimTimeline.timestamp.asc())
        .all()
    )
