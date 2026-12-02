from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import SessionLocal
from backend.models import User
from backend.models.claim import Claim
from backend.models.claim_service import ClaimService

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


@router.get("/")
def get_all_claims(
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
        "clinic_id": claim.clinic_id,
        "services": [
            {
                "id": s.id,
                "code": s.code,
                "fee": s.fee,
                "allowed_amount": s.allowed_amount,
                "paid_amount": s.paid_amount
            }
            for s in claim.services
        ]
    }


@router.post("/")
def create_claim(
    username: str,
    claim: dict,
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

    new_claim = Claim(
        claim_id=claim["claim_id"],
        patient_name=claim["patient_name"],
        carrier_id=claim["carrier_id"],
        clinic_id=user.clinic_id
    )

    db.add(new_claim)
    db.commit()
    db.refresh(new_claim)

    return {
        "id": new_claim.id,
        "claim_id": new_claim.claim_id,
        "patient_name": new_claim.patient_name,
        "carrier_id": new_claim.carrier_id,
        "clinic_id": new_claim.clinic_id
    }


@router.post("/{claim_id}/services")
def add_service(
    claim_id: str,
    service: dict,
    db: Session = Depends(get_db)
):
    claim = (
        db.query(Claim)
        .filter(Claim.claim_id == claim_id)
        .first()
    )

    if not claim:
        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    new_service = ClaimService(
        claim_id=claim.id,
        code=service["code"],
        fee=service["fee"],
        allowed_amount=service.get("allowed_amount"),
        paid_amount=service.get("paid_amount")
    )

    db.add(new_service)
    db.commit()
    db.refresh(new_service)

    return {
        "service_id": new_service.id,
        "claim_id": claim.claim_id
    }