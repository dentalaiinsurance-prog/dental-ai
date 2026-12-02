from fastapi import APIRouter, Query
import os
import json

router = APIRouter()

CLAIMS_DIR = "processed_claims"


@router.get("/search")
def search_claims(
    query: str = Query("", description="Search text"),
    risk: str = Query("", description="LOW, MEDIUM, HIGH"),
    underpaid: str = Query("", description="true or false")
):
    results = []

    for filename in os.listdir(CLAIMS_DIR):
        if filename.endswith(".json"):
            path = os.path.join(CLAIMS_DIR, filename)
            with open(path, "r") as f:
                claim = json.load(f)

            parsed = claim["parsed"]
            denial = claim["denial_prediction"]
            under = claim["underpayment"]

            # Text match
            text_blob = (
                f"{parsed.get('patient', '')} "
                f"{parsed.get('claim_id', '')} "
                f"{parsed.get('procedure_code', '')}"
            ).lower()

            if query.lower() not in text_blob:
                continue

            # Risk filter
            if risk and denial["risk_level"] != risk:
                continue

            # Underpayment filter
            if underpaid == "true" and not under["is_underpaid"]:
                continue
            if underpaid == "false" and under["is_underpaid"]:
                continue

            results.append(claim)

    return {"results": results}
