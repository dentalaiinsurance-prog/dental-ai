from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def log_export(
    db: Session,
    claim_id: int,
    user_id: int,
    export_type: str,
    destination: str = "",
    notes: str = ""
):
    """
    Log an export event for a claim.
    export_type examples:
    - 837D
    - PDF
    - portal_submission
    - batch_export
    """

    export = models.ClaimExportHistory(
        claim_id=claim_id,
        user_id=user_id,
        export_type=export_type,
        destination=destination,
        notes=notes,
        timestamp=datetime.utcnow()
    )

    db.add(export)
    db.commit()
    db.refresh(export)

    return export


def list_exports(db: Session, claim_id: int):
    """
    Return all export history records for a claim.
    """

    return (
        db.query(models.ClaimExportHistory)
        .filter(models.ClaimExportHistory.claim_id == claim_id)
        .order_by(models.ClaimExportHistory.timestamp.asc())
        .all()
    )
