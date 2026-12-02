from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.notes import add_claim_note, list_claim_notes

router = APIRouter(prefix="/claim-notes", tags=["Claim Notes"])


@router.post("/{claim_id}/add")
def add_note(
    claim_id: int,
    content: str,
    note_type: str = "internal",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    note = add_claim_note(
        db=db,
        claim_id=claim_id,
        user_id=user.id,
        content=content,
        note_type=note_type
    )

    return note


@router.get("/{claim_id}")
def get_notes(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    notes = list_claim_notes(db, claim_id)
    return notes
