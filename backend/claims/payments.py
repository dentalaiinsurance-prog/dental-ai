from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def add_payment(
    db: Session,
    claim_id: int,
    amount: float,
    payment_type: str,
    source: str,
    received_by: int,
    note: str = ""
):
    """
    Add a payment record for a claim.
    payment_type: "insurance" or "patient"
    source: e.g. "Delta Dental", "MetLife", "Patient", etc.
    """

    payment = models.ClaimPayment(
        claim_id=claim_id,
        amount=amount,
        payment_type=payment_type,
        source=source,
        note=note,
        received_by=received_by,
        timestamp=datetime.utcnow()
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment


def list_payments(db: Session, claim_id: int):
    """
    Return all payments for a claim.
    """

    return (
        db.query(models.ClaimPayment)
        .filter(models.ClaimPayment.claim_id == claim_id)
        .order_by(models.ClaimPayment.timestamp.asc())
        .all()
    )


def calculate_total_paid(db: Session, claim_id: int):
    """
    Calculate total paid amount for a claim.
    """

    payments = list_payments(db, claim_id)
    return sum(p.amount for p in payments)
