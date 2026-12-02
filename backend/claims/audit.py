from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def log_audit_event(
    db: Session,
    claim_id: int,
    user_id: int,
    action: str,
    field: str = "",
    old_value: str = "",
    new_value: str = "",
    description: str = ""
):
    """
    Log an audit event for a claim.
    """

    audit = models.ClaimAuditLog(
        claim_id=claim_id,
        user_id=user_id,
        action=action,
        field=field,
        old_value=old_value,
        new_value=new_value,
        description=description,
        timestamp=datetime.utcnow()
    )

    db.add(audit)
    db.commit()
    db.refresh(audit)

    return audit


def list_audit_events(db: Session, claim_id: int):
    """
    Return all audit events for a claim.
    """

    return (
        db.query(models.ClaimAuditLog)
        .filter(models.ClaimAuditLog.claim_id == claim_id)
        .order_by(models.ClaimAuditLog.timestamp.asc())
        .all()
    )
