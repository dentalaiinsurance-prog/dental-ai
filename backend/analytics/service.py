from sqlalchemy.orm import Session
from backend.db import models


def compute_clinic_analytics(clinic_id: int, db: Session):
    # Get all patients in clinic
    patients = db.query(models.Patient).filter(
        models.Patient.clinic_id == clinic_id
    ).all()

    patient_ids = [p.id for p in patients]

    # Get all claims for those patients
    claims = db.query(models.Claim).filter(
        models.Claim.patient_id.in_(patient_ids)
    ).all()

    total_claims = len(claims)

    # Automation results
    underpayments = []
    denials = []
    adjustments = []

    for claim in claims:
        for result in claim.automation_results:
            if result.result_type == "underpayment":
                underpayments.append(result)
            elif result.result_type == "denial":
                denials.append(result)
            elif result.result_type == "adjustment":
                adjustments.append(result)

    # Sum amounts
    underpayment_amount = sum(
        float(r.details_json().get("difference", 0)) for r in underpayments
    )

    adjustment_amount = sum(
        sum(r.details_json().get("adjustments", [])) for r in adjustments
    )

    return {
        "clinic_id": clinic_id,
        "total_claims": total_claims,
        "total_underpayments": len(underpayments),
        "total_denials": len(denials),
        "total_adjustments": len(adjustments),
        "underpayment_amount": underpayment_amount,
        "adjustment_amount": adjustment_amount,
        "metrics": [
            {"name": "Underpayment Rate", "value": len(underpayments) / total_claims if total_claims else 0},
            {"name": "Denial Rate", "value": len(denials) / total_claims if total_claims else 0},
            {"name": "Adjustment Rate", "value": len(adjustments) / total_claims if total_claims else 0},
        ]
    }
