from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Claim
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def refresh_claim_status(claim_id: str) -> Dict[str, Any]:
    """
    Refreshes claim status from payer AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real claim status endpoint
    # ---------------------------------------
    with httpx.Client() as client:
        r = client.get(f"{BASE_URL}/claim/status?claim_id={claim_id}")
        status_data = r.json()

    # ---------------------------------------
    # 2. Write refreshed status into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    claim = db.query(Claim).filter(Claim.id == int(claim_id)).first()
    if claim:

        # Example: update claim status from payer
        new_status = status_data.get("status", None)
        if new_status:
            claim.status = new_status

        # Example: update paid amount if provided
        if "paid" in status_data:
            claim.total_paid = status_data["paid"]

        db.add(claim)
        db.commit()
        db.refresh(claim)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "status_refresh",
        "claim_id": claim_id,
        "status": "completed",
        "response": status_data
    }
