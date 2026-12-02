from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Claim, Appeal
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def generate_appeal_for_claim(claim_id: str) -> Dict[str, Any]:
    """
    Generates an appeal packet for a claim AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real appeal generator endpoint
    # ---------------------------------------
    payload = {"claim_id": claim_id}

    with httpx.Client() as client:
        r = client.post(f"{BASE_URL}/appeals/generate", json=payload)
        appeal_data = r.json()

    # ---------------------------------------
    # 2. Write appeal results into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    claim = db.query(Claim).filter(Claim.id == int(claim_id)).first()
    if claim:

        # Extract packet path from your response
        packet_path = appeal_data.get("packet_path", "")

        # Create Appeal record
        appeal_record = Appeal(
            claim_id=claim.id,
            packet_path=packet_path,
        )
        db.add(appeal_record)

        # Example: update claim status
        claim.status = "appeal_generated"
        db.add(claim)

        db.commit()
        db.refresh(appeal_record)
        db.refresh(claim)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "appeal_generation",
        "claim_id": claim_id,
        "status": "completed",
        "response": appeal_data
    }
