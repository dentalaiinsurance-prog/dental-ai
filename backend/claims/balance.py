from sqlalchemy.orm import Session
from backend.db import models


def calculate_claim_balance(db: Session, claim_id: int):
    """
    Calculate full financial breakdown for a claim.
    """

    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        return None

    # Charges
    charges = sum(item.charge_amount for item in claim.line_items)

    # Allowed amounts
    allowed = sum(item.allowed_amount for item in claim.line_items)

    # Adjustments
    adjustments = sum(item.adjustment_amount for item in claim.line_items)

    # Payments
    payments = (
        db.query(models.ClaimPayment)
        .filter(models.ClaimPayment.claim_id == claim_id)
        .all()
    )
    total_paid = sum(p.amount for p in payments)

    # Patient responsibility
    patient_resp = charges - allowed

    # Insurance responsibility
    insurance_resp = allowed - total_paid

    # Remaining balance
    remaining_balance = charges - total_paid - adjustments

    # Overpayment detection
    overpaid = total_paid > charges

    return {
        "claim_id": claim_id,
        "charges": charges,
        "allowed": allowed,
        "adjustments": adjustments,
        "total_paid": total_paid,
        "patient_responsibility": patient_resp,
        "insurance_responsibility": insurance_resp,
        "remaining_balance": remaining_balance,
        "overpaid": overpaid
    }
