from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user

router = APIRouter(prefix="/claims", tags=["Claims"])


# ============================
# CREATE CLAIM
# ============================
@router.post("/")
def create_claim(
    claim_data: dict,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = models.Claim(
        patient_id=claim_data.get("patient_id"),
        provider_id=claim_data.get("provider_id"),
        clinic_id=user.active_clinic_id,
        status="submitted"
    )

    db.add(claim)
    db.commit()
    db.refresh(claim)

    return claim


# ============================
# GET CLAIM BY ID
# ============================
@router.get("/{claim_id}")
def get_claim(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    return claim


# ============================
# LIST CLAIMS FOR CLINIC
# ============================
@router.get("/")
def list_claims(
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claims = (
        db.query(models.Claim)
        .filter(models.Claim.clinic_id == user.active_clinic_id)
        .all()
    )
    return claims


# ============================
# DELETE CLAIM
# ============================
@router.delete("/{claim_id}")
def delete_claim(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    db.delete(claim)
    db.commit()

    return {"message": "Claim deleted"}
