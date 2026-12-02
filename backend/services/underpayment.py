from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Claim, Underpayment
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def detect_underpayments_for_claim(claim_id: str) -> Dict[str, Any]:
    """
    Detects underpayments for a claim AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real underpayment details endpoint
    # ---------------------------------------
    with httpx.Client() as client:
        r = client.get(f"{BASE_URL}/underpayments/details/{claim_id}")
        underpay_data = r.json()

    # ---------------------------------------
    # 2. Write underpayment results into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    claim = db.query(Claim).filter(Claim.id == int(claim_id)).first()
    if claim:

        # Extract fields from your underpayment response
        expected = underpay_data.get("expected", 0.0)
        paid = underpay_data.get("paid", 0.0)
        difference = underpay_data.get("difference", 0.0)
        note = underpay_data.get("note", "")

        # Create Underpayment record
        underpay_record = Underpayment(
            claim_id=claim.id,
            expected=expected,
            paid=paid,
            difference=difference,
            note=note,
            resolved=False,
        )
        db.add(underpay_record)

        # Update claim totals if needed
        claim.total_paid = paid
        db.add(claim)

        db.commit()
        db.refresh(underpay_record)
        db.refresh(claim)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "underpayment_detection",
        "claim_id": claim_id,
        "status": "completed",
        "response": underpay_data
    }
