from sqlalchemy.orm import Session
from backend.db import models


# ============================
# GET CLAIM WITH DETAILS
# ============================
def get_claim_details(claim_id: int, db: Session):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        return None

    return {
        "claim": claim,
        "eobs": claim.eobs,
        "automation_results": claim.automation_results
    }


# ============================
# LIST CLAIMS FOR ACTIVE CLINIC
# ============================
def list_claims_for_clinic(user, db: Session):
    if user.active_clinic_id is None:
        return []

    # Get all patients in clinic
    patients = db.query(models.Patient).all()

    # Filter claims by patients in clinic
    claims = db.query(models.Claim).filter(
        models.Claim.patient_id.in_([p.id for p in patients])
    ).all()

    return claims
