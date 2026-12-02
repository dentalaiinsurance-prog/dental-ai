import json
from typing import Dict, Any, List

from auto_submission import list_claim_submissions, list_appeal_submissions
from payer_response import list_payer_responses
from appeals_tracking import list_appeals


def build_timeline(procedure_code: str) -> List[Dict[str, Any]]:
    """
    Builds a chronological timeline for a claim:
      - submission
      - payer responses
      - denial
      - appeal submission
      - appeal outcome
      - adjustments
      - reopened claim
      - final payment
    """

    timeline: List[Dict[str, Any]] = []

    # ---------------------------------------------------------
    # Claim submissions
    # ---------------------------------------------------------
    for s in list_claim_submissions():
        if s.get("procedure_code") == procedure_code:
            timeline.append({
                "type": "claim_submission",
                "timestamp": s["timestamp"],
                "submission_id": s["submission_id"],
                "payer": s["payer"],
                "details": s
            })

    # ---------------------------------------------------------
    # Payer responses
    # ---------------------------------------------------------
    for r in list_payer_responses():
        if r.get("procedure_code") == procedure_code:
            timeline.append({
                "type": "payer_response",
                "timestamp": r["timestamp"],
                "submission_id": r["submission_id"],
                "payer": r["payer"],
                "details": r["response"]
            })

    # ---------------------------------------------------------
    # Appeal submissions
    # ---------------------------------------------------------
    for a in list_appeal_submissions():
        if a.get("procedure_code") == procedure_code:
            timeline.append({
                "type": "appeal_submission",
                "timestamp": a["timestamp"],
                "submission_id": a["submission_id"],
                "payer": a["payer"],
                "details": a
            })

    # ---------------------------------------------------------
    # Appeal outcomes (from appeals_tracking)
    # ---------------------------------------------------------
    for ap in list_appeals():
        if ap.get("procedure_code") == procedure_code:
            timeline.append({
                "type": "appeal_outcome",
                "timestamp": ap["timestamp"],
                "payer": ap["payer"],
                "details": ap
            })

    # ---------------------------------------------------------
    # Sort timeline chronologically
    # ---------------------------------------------------------
    timeline.sort(key=lambda x: x["timestamp"])

    return timeline
