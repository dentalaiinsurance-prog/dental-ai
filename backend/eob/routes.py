from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user

from backend.ocr.extract import extract_text_from_pdf
from backend.carriers.detector import detect_carrier
from backend.eob.parser import parse_eob_data

router = APIRouter(prefix="/eob", tags=["EOB"])


@router.post("/upload/{claim_id}")
async def upload_eob(
    claim_id: int,
    file: UploadFile = File(...),
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Validate claim exists
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    # Read PDF bytes
    pdf_bytes = await file.read()

    # OCR extraction
    raw_text = extract_text_from_pdf(pdf_bytes)

    # Auto-detect carrier
    carrier = detect_carrier(raw_text)

    # Parse EOB using carrier-specific logic
    extracted = parse_eob_data(raw_text, carrier)

    # Save EOB record
    eob = models.EOB(
        claim_id=claim_id,
        raw_text=raw_text,
        extracted_data=extracted
    )

    db.add(eob)
    db.commit()
    db.refresh(eob)

    return {
        "carrier": carrier,
        "eob": eob
    }
