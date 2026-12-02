from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas.claim_intake import ClaimIntake
from db import SessionLocal
from models.claim import Claim
from models.claim_service import ClaimService
from datetime import datetime

router = APIRouter(prefix="/claims", tags=["claims"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/intake")
async def intake_claim(claim: ClaimIntake, db: Session = Depends(get_db)):
    db_claim = Claim(
        claim_id=claim.claim_id,
        patient_id=claim.patient_id,
        provider_id=claim.provider_id,
        carrier_id=claim.carrier_id,
        date_of_service=datetime.fromisoformat(claim.date_of_service).date(),
    )

    db.merge(db_claim)
    db.commit()

    # Save service lines
    db.query(ClaimService).filter(ClaimService.claim_id == claim.claim_id).delete()

    for svc in claim.services:
        db_svc = ClaimService(
            claim_id=claim.claim_id,
            cdt_code=svc.cdt_code,
            fee=svc.fee
        )
        db.add(db_svc)

    db.commit()

    return {"status": "ok", "message": "Claim saved", "claim_id": claim.claim_id}
