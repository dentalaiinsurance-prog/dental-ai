from fastapi import APIRouter
import os
import json

from rules_engine import evaluate_rules

router = APIRouter()

CLAIMS_DIR = "processed_claims"


@router.get("/rules/{claim_id}")
def get_rules(claim_id: str):
    claim_file = os.path.join(CLAIMS_DIR, f"{claim_id}.json")

    if not os.path.exists(claim_file):
        return {"error": "Claim not found."}

    with open(claim_file, "r") as f:
        claim = json.load(f)

    parsed = claim["parsed"]
    rules = evaluate_rules(parsed)

    return {
        "claim_id": claim_id,
        "rules": rules
    }
