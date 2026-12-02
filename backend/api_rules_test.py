from fastapi import APIRouter
import os
import json

from rules_engine import evaluate_rules

router = APIRouter()

CLAIMS_DIR = "processed_claims"


@router.post("/rules/test")
def test_rules(claim: dict):
    """Test rules against a manually provided claim JSON."""
    results = evaluate_rules(claim)
    return {"results": results}


@router.get("/rules/test/{claim_id}")
def test_rules_by_id(claim_id: str):
    """Test rules against an existing processed claim."""
    path = os.path.join(CLAIMS_DIR, f"{claim_id}.json")

    if not os.path.exists(path):
        return {"error": "Claim not found"}

    with open(path, "r") as f:
        claim = json.load(f)

    parsed = claim.get("parsed", {})
    results = evaluate_rules(parsed)

    return {
        "claim_id": claim_id,
        "results": results,
        "parsed": parsed
    }
