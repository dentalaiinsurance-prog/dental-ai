from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import SessionLocal
from backend.models import Claim, User

router = APIRouter(
    prefix="/underpayment",
    tags=["Underpayment Detection"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/{claim_id}")
def detect_underpayment(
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

    services = claim.services

    underpaid_services = []
    total_underpaid = 0

    for s in services:
        allowed = s.allowed_amount or 0
        paid = s.paid_amount or 0

        if paid < allowed:
            diff = allowed - paid

            total_underpaid += diff

            underpaid_services.append({
                "code": s.code,
                "allowed_amount": allowed,
                "paid_amount": paid,
                "underpaid_amount": diff
            })

    return {
        "claim_id": claim.claim_id,
        "clinic_id": claim.clinic_id,
        "total_underpaid": total_underpaid,
        "underpaid_services": underpaid_services,
        "notes": (
            "Underpayment detected"
            if total_underpaid > 0
            else "No underpayment detected"
        )
    }