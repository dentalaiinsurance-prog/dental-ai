import os
import json
from datetime import datetime
from typing import Dict, Any, List

RESPONSE_DIR = "payer_responses"
RESPONSE_LOG = os.path.join(RESPONSE_DIR, "responses.jsonl")


def ensure_dir():
    os.makedirs(RESPONSE_DIR, exist_ok=True)


# ---------------------------------------------------------
# Record Payer Response
# ---------------------------------------------------------

def record_payer_response(
    submission_id: str,
    claim: Dict[str, Any],
    response: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Stores payer responses such as:
      - adjudication
      - denial
      - partial payment
      - adjustment codes
      - reopened claim
      - appeal outcome
    """

    ensure_dir()

    record = {
        "timestamp": datetime.now().isoformat(),
        "submission_id": submission_id,
        "claim": claim,
        "payer": claim.get("payer", "UNKNOWN"),
        "procedure_code": claim.get("procedure_code", "UNKNOWN"),
        "response": response
    }

    with open(RESPONSE_LOG, "a") as f:
        f.write(json.dumps(record) + "\n")

    return record


# ---------------------------------------------------------
# List All Responses
# ---------------------------------------------------------

def list_payer_responses() -> List[Dict[str, Any]]:
    ensure_dir()

    if not os.path.exists(RESPONSE_LOG):
        return []

    records = []
    with open(RESPONSE_LOG, "r") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except:
                continue

    return records


# ---------------------------------------------------------
# Get Responses For a Specific Claim
# ---------------------------------------------------------

def get_responses_for_claim(procedure_code: str) -> List[Dict[str, Any]]:
    all_responses = list_payer_responses()
    return [
        r for r in all_responses
        if r.get("procedure_code") == procedure_code
    ]


# ---------------------------------------------------------
# Get Responses For a Submission ID
# ---------------------------------------------------------

def get_responses_for_submission(submission_id: str) -> List[Dict[str, Any]]:
    all_responses = list_payer_responses()
    return [
        r for r in all_responses
        if r.get("submission_id") == submission_id
    ]
