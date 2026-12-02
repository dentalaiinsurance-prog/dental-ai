from sqlalchemy.orm import Session
from backend.db import models


def compute_provider_analytics(provider_id: int, db: Session):
    # Get provider
    provider = db.query(models.Provider).filter(models.Provider.id == provider_id).first()
    if not provider:
        return None

    # Get claims for provider
    claims = db.query(models.Claim).filter(
        models.Claim.provider_id == provider_id
    ).all()

    total_claims = len(claims)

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

    underpayment_amount = sum(
        float(r.details_json().get("difference", 0)) for r in underpayments
    )

    adjustment_amount = sum(
        sum(r.details_json().get("adjustments", [])) for r in adjustments
    )

    return {
        "provider_id": provider.id,
        "provider_name": provider.name,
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
