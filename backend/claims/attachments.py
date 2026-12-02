from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def save_attachment(
    db: Session,
    claim_id: int,
    filename: str,
    file_bytes: bytes,
    uploaded_by: int,
    attachment_type: str = "document"
):
    """
    Save an attachment for a claim.
    """

    attachment = models.ClaimAttachment(
        claim_id=claim_id,
        filename=filename,
        file_bytes=file_bytes,
        attachment_type=attachment_type,
        uploaded_by=uploaded_by,
        timestamp=datetime.utcnow()
    )

    db.add(attachment)
    db.commit()
    db.refresh(attachment)

    return attachment


def list_attachments(db: Session, claim_id: int):
    """
    Return all attachments for a claim.
    """

    return (
        db.query(models.ClaimAttachment)
        .filter(models.ClaimAttachment.claim_id == claim_id)
        .order_by(models.ClaimAttachment.timestamp.asc())
        .all()
    )
