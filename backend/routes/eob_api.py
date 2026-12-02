from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session

import tempfile
import os

from backend.db.database import SessionLocal
from backend.models import User
from backend.models.claim import Claim
from backend.models.claim_service import ClaimService

router = APIRouter(
    prefix="/eob",
    tags=["EOB Processing"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Replace later with your real OCR pipeline
def extract_eob_data(file_path: str):
    return {
        "claim_id": "TEMP-123",
        "services": [
            {
                "code": "D1110",
                "fee": 100,
                "allowed_amount": 80,
                "paid_amount": 70
            },
            {
                "code": "D2740",
                "fee": 900,
                "allowed_amount": 750,
                "paid_amount": 600
            }
        ]
    }


@router.post("/upload")
async def upload_eob(
    username: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    user = (
        db.query(User)
        .filter(User.username == username)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as tmp:
        tmp.write(await file.read())
        temp_path = tmp.name

    try:
        data = extract_eob_data(temp_path)
    finally:
        os.remove(temp_path)

    claim_id = data["claim_id"]

    claim = (
        db.query(Claim)
        .filter(
            Claim.claim_id == claim_id,
            Claim.clinic_id == user.clinic_id
        )
        .first()
    )

    if not claim:
        claim = Claim(
            claim_id=claim_id,
            patient_name="Unknown",
            carrier_id="Unknown",
            clinic_id=user.clinic_id
        )

        db.add(claim)
        db.commit()
        db.refresh(claim)

    for s in data["services"]:
        service = ClaimService(
            claim_id=claim.id,
            code=s["code"],
            fee=s["fee"],
            allowed_amount=s["allowed_amount"],
            paid_amount=s["paid_amount"]
        )

        db.add(service)

    db.commit()

    return {
        "message": "EOB processed",
        "claim_id": claim.claim_id,
        "clinic_id": claim.clinic_id,
        "services_added": len(data["services"])
    }


@router.get("/{claim_id}")
def get_eob_data(
    claim_id: str,
    username: str,
    db: Session = Depends(get_db)
):
    user = (
        db.query(User)
        .filter(User.username == username)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    claim = (
        db.query(Claim)
        .filter(
            Claim.claim_id == claim_id,
            Claim.clinic_id == user.clinic_id
        )
        .first()
    )

    if not claim:
        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    return {
        "claim_id": claim.claim_id,
        "patient_name": claim.patient_name,
        "carrier_id": claim.carrier_id,
        "clinic_id": claim.clinic_id,
        "services": [
            {
                "code": s.code,
                "fee": s.fee,
                "allowed_amount": s.allowed_amount,
                "paid_amount": s.paid_amount
            }
            for s in claim.services
        ]
    }