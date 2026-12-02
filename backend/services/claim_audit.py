from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Claim
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def run_claim_audit(claim_id: str) -> Dict[str, Any]:
    """
    Runs claim audit AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real claim audit endpoint
    # ---------------------------------------
    with httpx.Client() as client:
        r = client.get(f"{BASE_URL}/automation/run/{claim_id}")
        audit_data = r.json()

    # ---------------------------------------
    # 2. Write audit results into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    claim = db.query(Claim).filter(Claim.id == int(claim_id)).first()
    if claim:

        # Example: update claim status based on audit findings
        if "status" in audit_data:
            claim.status = audit_data["status"]

        # Example: store audit summary if provided
        if "summary" in audit_data:
            # You can add a column later for audit summary
            pass

        db.add(claim)
        db.commit()
        db.refresh(claim)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "claim_audit",
        "claim_id": claim_id,
        "status": "completed",
        "response": audit_data
    }
