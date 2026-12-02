import os
import json
from datetime import datetime
from typing import Dict, Any, List

SUBMISSION_DIR = "submissions"
CLAIM_LOG = os.path.join(SUBMISSION_DIR, "claim_submissions.jsonl")
APPEAL_LOG = os.path.join(SUBMISSION_DIR, "appeal_submissions.jsonl")


def ensure_dir():
    os.makedirs(SUBMISSION_DIR, exist_ok=True)


# ---------------------------------------------------------
# Claim Submission
# ---------------------------------------------------------

def submit_claim(claim: Dict[str, Any]) -> Dict[str, Any]:
    """
    Simulates claim submission.
    In real production, this would call:
      - payer API
      - clearinghouse API
      - EDI 837D export
    """

    ensure_dir()

    record = {
        "timestamp": datetime.now().isoformat(),
        "claim": claim,
        "status": "submitted",
        "payer": claim.get("payer", "UNKNOWN"),
        "procedure_code": claim.get("procedure_code", "UNKNOWN"),
        "submission_id": f"CLM-{int(datetime.now().timestamp())}"
    }

    with open(CLAIM_LOG, "a") as f:
        f.write(json.dumps(record) + "\n")

    return record


def list_claim_submissions() -> List[Dict[str, Any]]:
    ensure_dir()
    if not os.path.exists(CLAIM_LOG):
        return []

    records = []
    with open(CLAIM_LOG, "r") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except:
                continue

    return records


# ---------------------------------------------------------
# Appeal Submission
# ---------------------------------------------------------

def submit_appeal(claim: Dict[str, Any], appeal_letter: str) -> Dict[str, Any]:
    """
    Simulates appeal submission.
    In real production, this would call:
      - payer portal upload
      - clearinghouse appeal API
      - EDI 277CA tracking
    """

    ensure_dir()

    record = {
        "timestamp": datetime.now().isoformat(),
        "claim": claim,
        "appeal_letter": appeal_letter,
        "status": "submitted",
        "payer": claim.get("payer", "UNKNOWN"),
        "procedure_code": claim.get("procedure_code", "UNKNOWN"),
        "submission_id": f"APL-{int(datetime.now().timestamp())}"
    }

    with open(APPEAL_LOG, "a") as f:
        f.write(json.dumps(record) + "\n")

    return record


def list_appeal_submissions() -> List[Dict[str, Any]]:
    ensure_dir()
    if not os.path.exists(APPEAL_LOG):
        return []

    records = []
    with open(APPEAL_LOG, "r") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except:
                continue

    return records
