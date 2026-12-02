from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Claim
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def run_eligibility_for_claim(claim_id: str) -> Dict[str, Any]:
    """
    Runs eligibility check AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real eligibility endpoint
    # ---------------------------------------
    payload = {"claim_id": claim_id}

    with httpx.Client() as client:
        response = client.post(f"{BASE_URL}/eligibility/check", json=payload)
        data = response.json()

    # ---------------------------------------
    # 2. Write results into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    claim = db.query(Claim).filter(Claim.id == int(claim_id)).first()
    if claim:
        # Example: update claim status based on eligibility
        if "eligible" in data:
            claim.status = "eligible" if data["eligible"] else "ineligible"

        db.add(claim)
        db.commit()
        db.refresh(claim)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "eligibility",
        "claim_id": claim_id,
        "status": "completed",
        "response": data
    }
