from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Claim, EOB
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def process_eobs_for_claim(claim_id: str) -> Dict[str, Any]:
    """
    Extracts EOBs for a claim AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real EOB extraction endpoint
    # ---------------------------------------
    payload = {"claim_id": claim_id}

    with httpx.Client() as client:
        r = client.post(f"{BASE_URL}/extract-eob", json=payload)
        eob_data = r.json()

    # ---------------------------------------
    # 2. Write EOB results into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    claim = db.query(Claim).filter(Claim.id == int(claim_id)).first()
    if claim:

        # Extract values from your EOB response
        allowed = eob_data.get("allowed", 0.0)
        paid = eob_data.get("paid", 0.0)
        patient_resp = eob_data.get("patient_resp", 0.0)
        raw_text = eob_data.get("raw_text", "")

        # Create EOB record
        eob_record = EOB(
            claim_id=claim.id,
            raw_text=raw_text,
            allowed=allowed,
            paid=paid,
            patient_resp=patient_resp,
        )
        db.add(eob_record)

        # Update claim totals
        claim.total_paid = paid
        db.add(claim)

        db.commit()
        db.refresh(eob_record)
        db.refresh(claim)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "eob_processing",
        "claim_id": claim_id,
        "status": "completed",
        "response": eob_data
    }
