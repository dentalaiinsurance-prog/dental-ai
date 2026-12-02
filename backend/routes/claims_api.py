from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import SessionLocal
from backend.models import Claim, User

router = APIRouter(
    prefix="/claims",
    tags=["Claims"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_claim(
    username: str,
    claim_id: str,
    patient_name: str,
    carrier_id: str,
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

    existing = (
        db.query(Claim)
        .filter(Claim.claim_id == claim_id)
        .first()
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Claim already exists"
        )

    claim = Claim(
        claim_id=claim_id,
        patient_name=patient_name,
        carrier_id=carrier_id,
        clinic_id=user.clinic_id
    )

    db.add(claim)
    db.commit()
    db.refresh(claim)

    return {
        "message": "Claim created",
        "id": claim.id,
        "claim_id": claim.claim_id,
        "clinic_id": claim.clinic_id
    }


@router.get("/")
def list_claims(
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

    claims = (
        db.query(Claim)
        .filter(
            Claim.clinic_id == user.clinic_id
        )
        .all()
    )

    return [
        {
            "id": c.id,
            "claim_id": c.claim_id,
            "patient_name": c.patient_name,
            "carrier_id": c.carrier_id,
            "clinic_id": c.clinic_id
        }
        for c in claims
    ]


@router.get("/{claim_id}")
def get_claim(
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
        "id": claim.id,
        "claim_id": claim.claim_id,
        "patient_name": claim.patient_name,
        "carrier_id": claim.carrier_id,
        "clinic_id": claim.clinic_id
    }