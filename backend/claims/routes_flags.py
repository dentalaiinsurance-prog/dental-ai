from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.flags import add_flag, remove_flag, list_flags

router = APIRouter(prefix="/claim-flags", tags=["Claim Flags"])


@router.post("/{claim_id}/add")
def add_claim_flag(
    claim_id: int,
    flag_type: str,
    description: str = "",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    flag = add_flag(
        db=db,
        claim_id=claim_id,
        user_id=user.id,
        flag_type=flag_type,
        description=description
    )

    return flag


@router.delete("/remove/{flag_id}")
def delete_claim_flag(
    flag_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    removed = remove_flag(db, flag_id)

    if not removed:
        raise HTTPException(status_code=404, detail="Flag not found")

    return {"message": "Flag removed"}


@router.get("/{claim_id}")
def get_claim_flags(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    flags = list_flags(db, claim_id)
    return flags
