from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Claim, ERA
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def process_eras_for_claim(claim_id: str) -> Dict[str, Any]:
    """
    Ingests ERA data for a claim AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real ERA dashboard/ingest endpoint
    # ---------------------------------------
    with httpx.Client() as client:
        r = client.get(f"{BASE_URL}/era/dashboard?claim_id={claim_id}")
        era_data = r.json()

    # ---------------------------------------
    # 2. Write ERA results into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    claim = db.query(Claim).filter(Claim.id == int(claim_id)).first()
    if claim:

        # Extract ERA fields from your response
        adjustments = era_data.get("adjustments", [])
        raw_text = era_data.get("raw_text", "")

        # Create ERA record
        era_record = ERA(
            claim_id=claim.id,
            raw_text=raw_text,
            adjustments=adjustments,
        )
        db.add(era_record)

        # Example: update claim totals based on ERA adjustments
        total_adjustment = 0.0
        for adj in adjustments:
            amount = adj.get("amount", 0.0)
            total_adjustment += amount

        claim.total_paid = (claim.total_paid or 0.0) + total_adjustment
        db.add(claim)

        db.commit()
        db.refresh(era_record)
        db.refresh(claim)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "era_processing",
        "claim_id": claim_id,
        "status": "completed",
        "response": era_data
    }
