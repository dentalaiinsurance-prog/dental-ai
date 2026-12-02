from fastapi import APIRouter, HTTPException
from backend.db.database import SessionLocal
from backend.models.claim import Claim
from backend.models import User

router = APIRouter(
    prefix="/reports",
    tags=["Reporting"]
)


@router.get("/summary")
def report_summary(username: str):

    db = SessionLocal()

    try:
        user = (
            db.query(User)
            .filter(User.username == username)
            .first()
        )

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        claims = (
            db.query(Claim)
            .filter(
                Claim.clinic_id == user.clinic_id
            )
            .all()
        )

        total_claims = len(claims)

        return {
            "clinic_id": user.clinic_id,
            "total_claims": total_claims,
            "submitted_claims": total_claims,
            "underpaid_claims": total_claims,
            "open_responses": total_claims
        }

    finally:
        db.close()


@router.get("/claims")
def claim_report(username: str):

    db = SessionLocal()

    try:
        user = (
            db.query(User)
            .filter(User.username == username)
            .first()
        )

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        claims = (
            db.query(Claim)
            .filter(
                Claim.clinic_id == user.clinic_id
            )
            .all()
        )

        return [
            {
                "claim_id": c.claim_id,
                "patient_name": c.patient_name,
                "carrier_id": c.carrier_id,
                "clinic_id": c.clinic_id
            }
            for c in claims
        ]

    finally:
        db.close()


@router.get("/executive")
def executive_report(username: str):

    db = SessionLocal()

    try:
        user = (
            db.query(User)
            .filter(User.username == username)
            .first()
        )

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        claims = (
            db.query(Claim)
            .filter(
                Claim.clinic_id == user.clinic_id
            )
            .all()
        )

        total_claims = len(claims)

        return {
            "clinic_id": user.clinic_id,
            "summary": {
                "total_claims": total_claims
            },
            "claims": [
                {
                    "claim_id": c.claim_id,
                    "patient_name": c.patient_name,
                    "carrier_id": c.carrier_id,
                    "clinic_id": c.clinic_id
                }
                for c in claims
            ]
        }

    finally:
        db.close()