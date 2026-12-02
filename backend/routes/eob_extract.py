from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from schemas.eob import EOBData, EOBServiceLine
from db import SessionLocal
from models.eob import EOB
from models.eob_service import EOBService

router = APIRouter(prefix="/eob", tags=["eob"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/extract")
async def extract_eob(file: UploadFile = File(...), db: Session = Depends(get_db)):
    pdf_bytes = await file.read()
    eob = fake_extract_eob(pdf_bytes)

    db_eob = EOB(
        claim_id=eob.claim_id,
        carrier_id=eob.carrier_id,
        total_charged=eob.total_charged,
        total_allowed=eob.total_allowed,
        total_paid=eob.total_paid,
        adjustments=eob.adjustments,
    )

    db.merge(db_eob)
    db.commit()

    # Save service lines
    db.query(EOBService).filter(EOBService.claim_id == eob.claim_id).delete()

    for svc in eob.services:
        db_svc = EOBService(
            claim_id=eob.claim_id,
            cdt_code=svc.cdt_code,
            charged_fee=svc.charged_fee,
            allowed_fee=svc.allowed_fee,
            paid_amount=svc.paid_amount,
            denial_reason=svc.denial_reason
        )
        db.add(db_svc)

    db.commit()

    return {"status": "ok", "eob": eob}
