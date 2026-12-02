from fastapi import APIRouter
import os
import json
from collections import Counter

router = APIRouter()

CLAIMS_DIR = "processed_claims"


@router.get("/analytics")
def get_analytics():
    claims = []

    for filename in os.listdir(CLAIMS_DIR):
        if filename.endswith(".json"):
            path = os.path.join(CLAIMS_DIR, filename)
            with open(path, "r") as f:
                claims.append(json.load(f))

    if not claims:
        return {"error": "No claims found."}

    # Denial risk distribution
    risk_levels = Counter(c["denial_prediction"]["risk_level"] for c in claims)

    # Underpayment count
    underpaid_count = sum(1 for c in claims if c["underpayment"]["is_underpaid"])

    # Procedure frequency
    procedures = Counter(c["parsed"].get("procedure_code", "UNKNOWN") for c in claims)

    # Insurer frequency (if available)
    insurers = Counter(c["parsed"].get("insurer", "UNKNOWN") for c in claims)

    return {
        "risk_levels": dict(risk_levels),
        "underpaid_count": underpaid_count,
        "total_claims": len(claims),
        "procedures": dict(procedures),
        "insurers": dict(insurers)
    }
