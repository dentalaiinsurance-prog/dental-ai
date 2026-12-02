from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.export_history import log_export, list_exports

router = APIRouter(prefix="/claim-export-history", tags=["Claim Export History"])


@router.post("/{claim_id}/log")
def log_claim_export(
    claim_id: int,
    export_type: str,
    destination: str = "",
    notes: str = "",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    export = log_export(
        db=db,
        claim_id=claim_id,
        user_id=user.id,
        export_type=export_type,
        destination=destination,
        notes=notes
    )

    return export


@router.get("/{claim_id}")
def get_claim_exports(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    exports = list_exports(db, claim_id)
    return exports
