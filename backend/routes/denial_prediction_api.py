from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
import pickle
import os

from backend.db.database import SessionLocal
from backend.models import Claim, User

router = APIRouter(
    prefix="/denial",
    tags=["Denial Prediction"]
)

MODEL_PATH = "denial_model.pkl"

# Load model once at startup
if os.path.exists(MODEL_PATH):
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
else:
    model = None


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/{claim_id}")
def predict_denial(
    claim_id: str,
    username: str,
    db: Session = Depends(get_db)
):
    if model is None:
        raise HTTPException(
            status_code=500,
            detail="ML model not trained yet"
        )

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

    claim = (
        db.query(Claim)
        .filter(
            Claim.claim_id == claim_id,
            Claim.clinic_id == user.clinic_id
        )
        .first()
    )

    if not claim:
        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    services = claim.services

    total_fee = sum(
        s.fee or 0
        for s in services
    )

    total_allowed = sum(
        s.allowed_amount or 0
        for s in services
    )

    total_paid = sum(
        s.paid_amount or 0
        for s in services
    )

    carrier_id_encoded = (
        hash(
            str(
                claim.carrier_id or ""
            ).lower()
        ) % 1000
    )

    X = [[
        total_fee,
        total_allowed,
        total_paid,
        carrier_id_encoded
    ]]

    prob = model.predict_proba(X)[0][1]

    risk_level = (
        "HIGH"
        if prob >= 0.7
        else "MEDIUM"
        if prob >= 0.4
        else "LOW"
    )

    return {
        "claim_id": claim.claim_id,
        "clinic_id": claim.clinic_id,
        "risk_score": float(prob),
        "risk_level": risk_level,
        "notes": "Denial risk predicted using trained RandomForest model."
    }