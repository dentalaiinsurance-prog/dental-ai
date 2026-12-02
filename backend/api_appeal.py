from fastapi import APIRouter
import os
import json

from appeal_service import generate_appeal_letter

router = APIRouter()

CLAIMS_DIR = "processed_claims"


@router.get("/appeal/{claim_id}")
def generate_appeal(claim_id: str):
    claim_file = os.path.join(CLAIMS_DIR, f"{claim_id}.json")

    if not os.path.exists(claim_file):
        return {"error": "Claim not found."}

    with open(claim_file, "r") as f:
        claim = json.load(f)

    parsed = claim["parsed"]
    denial_prediction = claim["denial_prediction"]

    letter = generate_appeal_letter(parsed, denial_prediction)

    return {
        "claim_id": claim_id,
        "appeal_letter": letter
    }
