from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def add_claim_note(
    db: Session,
    claim_id: int,
    user_id: int,
    content: str,
    note_type: str = "internal"
):
    """
    Add a note to a claim.
    note_type: "internal" or "external"
    """

    note = models.ClaimNote(
        claim_id=claim_id,
        user_id=user_id,
        content=content,
        note_type=note_type,
        timestamp=datetime.utcnow()
    )

    db.add(note)
    db.commit()
    db.refresh(note)

    return note


def list_claim_notes(db: Session, claim_id: int):
    """
    Return all notes for a claim.
    """

    return (
        db.query(models.ClaimNote)
        .filter(models.ClaimNote.claim_id == claim_id)
        .order_by(models.ClaimNote.timestamp.asc())
        .all()
    )
