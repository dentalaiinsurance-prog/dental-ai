from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Claim
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def run_denial_prediction_for_claim(claim_id: str) -> Dict[str, Any]:
    """
    Runs ML denial prediction AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real ML denial prediction endpoint
    # ---------------------------------------
    payload = {"claim_id": claim_id}

    with httpx.Client() as client:
        r = client.post(f"{BASE_URL}/ml/denial-prediction", json=payload)
        prediction_data = r.json()

    # ---------------------------------------
    # 2. Write prediction results into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    claim = db.query(Claim).filter(Claim.id == int(claim_id)).first()
    if claim:

        # Example: store denial risk level
        risk = prediction_data.get("risk", None)
        if risk:
            # You can add a column later for risk level
            # claim.denial_risk = risk
            pass

        # Example: update claim status if high risk
        if risk == "high":
            claim.status = "denial_risk_high"

        db.add(claim)
        db.commit()
        db.refresh(claim)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "response": prediction_data
    }
