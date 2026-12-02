from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from backend.db.database import SessionLocal
from backend.models import Claim, User

router = APIRouter(
    prefix="/submission",
    tags=["Auto Submission"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/submit/{claim_id}")
def submit_claim(
    claim_id: str,
    username: str,
    db: Session = Depends(get_db)
):
    user = (
        db.query(User)
        .filter(User.username == username)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    claim = (
        db.query(Claim)
        .filter(
            Claim.claim_id == claim_id,
            Claim.clinic_id == user.clinic_id
        )
        .first()
    )

    if not claim:
        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    submission_id = f"SUB-{claim.id:05d}"

    return {
        "status": "submitted",
        "claim_id": claim.claim_id,
        "clinic_id": claim.clinic_id,
        "submission_id": submission_id,
        "submitted_at": datetime.utcnow().isoformat()
    }


@router.get("/status/{claim_id}")
def submission_status(
    claim_id: str,
    username: str,
    db: Session = Depends(get_db)
):
    user = (
        db.query(User)
        .filter(User.username == username)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    claim = (
        db.query(Claim)
        .filter(
            Claim.claim_id == claim_id,
            Claim.clinic_id == user.clinic_id
        )
        .first()
    )

    if not claim:
        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    return {
        "claim_id": claim.claim_id,
        "clinic_id": claim.clinic_id,
        "status": "submitted"
    }