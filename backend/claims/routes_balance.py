from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.balance import calculate_claim_balance

router = APIRouter(prefix="/claim-balance", tags=["Claim Balance"])


@router.get("/{claim_id}")
def get_claim_balance(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    balance = calculate_claim_balance(db, claim_id)
    return balance
