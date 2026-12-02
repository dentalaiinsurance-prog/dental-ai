from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def create_sla(
    db: Session,
    claim_id: int,
    sla_type: str,
    due_date: datetime,
    created_by: int,
    description: str = ""
):
    """
    Create an SLA record for a claim.
    sla_type examples:
    - insurance_response
    - appeal_deadline
    - followup_deadline
    - internal_review
    """

    sla = models.ClaimSLA(
        claim_id=claim_id,
        sla_type=sla_type,
        due_date=due_date,
        created_by=created_by,
        description=description,
        status="open",
        created_at=datetime.utcnow()
    )

    db.add(sla)
    db.commit()
    db.refresh(sla)

    return sla


def complete_sla(
    db: Session,
    sla_id: int,
    completed_by: int
):
    """
    Mark an SLA as completed.
    """

    sla = db.query(models.ClaimSLA).filter(models.ClaimSLA.id == sla_id).first()

    if not sla:
        return None

    sla.status = "completed"
    sla.completed_by = completed_by
    sla.completed_at = datetime.utcnow()

    db.commit()
    db.refresh(sla)

    return sla


def list_slas(db: Session, claim_id: int):
    """
    Return all SLAs for a claim.
    """

    return (
        db.query(models.ClaimSLA)
        .filter(models.ClaimSLA.claim_id == claim_id)
        .order_by(models.ClaimSLA.due_date.asc())
        .all()
    )


def check_overdue_slas(db: Session, claim_id: int):
    """
    Return all overdue SLAs for a claim.
    """

    now = datetime.utcnow()

    return (
        db.query(models.ClaimSLA)
        .filter(models.ClaimSLA.claim_id == claim_id)
        .filter(models.ClaimSLA.status == "open")
        .filter(models.ClaimSLA.due_date < now)
        .order_by(models.ClaimSLA.due_date.asc())
        .all()
    )
