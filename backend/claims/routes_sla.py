from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.sla import (
    create_sla,
    complete_sla,
    list_slas,
    check_overdue_slas
)

router = APIRouter(prefix="/claim-sla", tags=["Claim SLA Tracking"])


@router.post("/{claim_id}/create")
def create_claim_sla(
    claim_id: int,
    sla_type: str,
    due_date: datetime,
    description: str = "",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    sla = create_sla(
        db=db,
        claim_id=claim_id,
        sla_type=sla_type,
        due_date=due_date,
        created_by=user.id,
        description=description
    )

    return sla


@router.post("/complete/{sla_id}")
def complete_claim_sla(
    sla_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    sla = complete_sla(db, sla_id, user.id)

    if not sla:
        raise HTTPException(status_code=404, detail="SLA not found")

    return sla


@router.get("/{claim_id}")
def get_claim_slas(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    slas = list_slas(db, claim_id)
    return slas


@router.get("/{claim_id}/overdue")
def get_overdue_slas(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    overdue = check_overdue_slas(db, claim_id)
    return overdue
