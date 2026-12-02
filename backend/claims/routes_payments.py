from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.payments import add_payment, list_payments, calculate_total_paid

router = APIRouter(prefix="/claim-payments", tags=["Claim Payments"])


@router.post("/{claim_id}/add")
def add_claim_payment(
    claim_id: int,
    amount: float,
    payment_type: str,
    source: str,
    note: str = "",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    payment = add_payment(
        db=db,
        claim_id=claim_id,
        amount=amount,
        payment_type=payment_type,
        source=source,
        received_by=user.id,
        note=note
    )

    return payment


@router.get("/{claim_id}")
def get_claim_payments(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    payments = list_payments(db, claim_id)
    return payments


@router.get("/{claim_id}/total")
def get_total_paid(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    total = calculate_total_paid(db, claim_id)
    return {"claim_id": claim_id, "total_paid": total}
