from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.attachments import save_attachment, list_attachments

router = APIRouter(prefix="/claim-attachments", tags=["Claim Attachments"])


@router.post("/{claim_id}/upload")
async def upload_attachment(
    claim_id: int,
    attachment_type: str = "document",
    file: UploadFile = File(...),
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    file_bytes = await file.read()

    attachment = save_attachment(
        db=db,
        claim_id=claim_id,
        filename=file.filename,
        file_bytes=file_bytes,
        uploaded_by=user.id,
        attachment_type=attachment_type
    )

    return attachment


@router.get("/{claim_id}")
def get_attachments(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    attachments = list_attachments(db, claim_id)
    return attachments
