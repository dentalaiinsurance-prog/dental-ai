from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import SessionLocal
from backend.models import Claim, ClaimService, User

router = APIRouter(
    prefix="/claim-services",
    tags=["Claim Services"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def add_service(
    username: str,
    claim_id: str,
    code: str,
    fee: float,
    allowed_amount: float,
    paid_amount: float,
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

    service = ClaimService(
        claim_id=claim.id,
        code=code,
        fee=fee,
        allowed_amount=allowed_amount,
        paid_amount=paid_amount
    )

    db.add(service)
    db.commit()
    db.refresh(service)

    return {
        "message": "Service added",
        "service_id": service.id,
        "claim_id": claim.claim_id,
        "clinic_id": claim.clinic_id
    }


@router.get("/{claim_id}")
def list_services(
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

    services = (
        db.query(ClaimService)
        .filter(
            ClaimService.claim_id == claim.id
        )
        .all()
    )

    return [
        {
            "id": s.id,
            "code": s.code,
            "fee": s.fee,
            "allowed_amount": s.allowed_amount,
            "paid_amount": s.paid_amount
        }
        for s in services
    ]