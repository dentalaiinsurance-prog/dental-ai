from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def save_portal_info(
    db: Session,
    clinic_id: int,
    portal_name: str,
    username: str,
    password: str
):
    """
    Save insurance portal login info for a clinic.
    """

    portal = models.InsurancePortal(
        clinic_id=clinic_id,
        portal_name=portal_name,
        username=username,
        password=password,
        updated_at=datetime.utcnow()
    )

    db.add(portal)
    db.commit()
    db.refresh(portal)

    return portal


def log_portal_sync(
    db: Session,
    claim_id: int,
    user_id: int,
    portal_name: str,
    portal_status: str,
    portal_reference: str = ""
):
    """
    Log a portal sync event for a claim.
    """

    sync = models.PortalSyncLog(
        claim_id=claim_id,
        user_id=user_id,
        portal_name=portal_name,
        portal_status=portal_status,
        portal_reference=portal_reference,
        timestamp=datetime.utcnow()
    )

    db.add(sync)
    db.commit()
    db.refresh(sync)

    return sync


def list_portal_sync_logs(db: Session, claim_id: int):
    """
    Return all portal sync logs for a claim.
    """

    return (
        db.query(models.PortalSyncLog)
        .filter(models.PortalSyncLog.claim_id == claim_id)
        .order_by(models.PortalSyncLog.timestamp.asc())
        .all()
    )
