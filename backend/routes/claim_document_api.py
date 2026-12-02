from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.db.database import SessionLocal
from backend.db.claim_document_model import ClaimDocument

router = APIRouter(
    prefix="/claim-documents",
    tags=["Claim History"]
)


class ClaimDocumentCreate(BaseModel):

    user_id: int

    file_name: str

    claim_number: str = ""

    member_name: str = ""

    member_id: str = ""

    raw_text: str


@router.get("/")
def get_all_claims(user_id: int):

    db = SessionLocal()

    try:

        claims = (
            db.query(ClaimDocument)
            .filter(
                ClaimDocument.user_id == user_id
            )
            .all()
        )

        return claims

    finally:

        db.close()


@router.get("/{claim_id}")
def get_claim(
    claim_id: int,
    user_id: int
):

    db = SessionLocal()

    try:

        claim = (
            db.query(ClaimDocument)
            .filter(
                ClaimDocument.id == claim_id,
                ClaimDocument.user_id == user_id
            )
            .first()
        )

        if not claim:
            raise HTTPException(
                status_code=404,
                detail="Claim not found"
            )

        return claim

    finally:

        db.close()


@router.post("/")
def save_claim(request: ClaimDocumentCreate):

    db = SessionLocal()

    try:

        claim = ClaimDocument(
            user_id=request.user_id,
            file_name=request.file_name,
            claim_number=request.claim_number,
            member_name=request.member_name,
            member_id=request.member_id,
            raw_text=request.raw_text
        )

        db.add(claim)

        db.commit()

        db.refresh(claim)

        return {
            "success": True,
            "claim_id": claim.id
        }

    finally:

        db.close()


@router.delete("/{claim_id}")
def delete_claim(
    claim_id: int,
    user_id: int
):

    db = SessionLocal()

    try:

        claim = (
            db.query(ClaimDocument)
            .filter(
                ClaimDocument.id == claim_id,
                ClaimDocument.user_id == user_id
            )
            .first()
        )

        if not claim:

            raise HTTPException(
                status_code=404,
                detail="Claim not found"
            )

        db.delete(claim)

        db.commit()

        return {
            "success": True
        }

    finally:

        db.close()