from fastapi import APIRouter
from typing import List, Dict, Any
from events.event_dispatcher import event_dispatcher

router = APIRouter(prefix="/claims", tags=["Claim Search"])


# ============================================================
# INTERNAL HELPERS
# ============================================================

def filter_by_claim(events: List[Dict[str, Any]], claim_id: str):
    return [e for e in events if e["claim_id"] == claim_id]


def filter_by_payer(events: List[Dict[str, Any]], payer: str):
    return [
        e for e in events
        if e["step"].split("_")[0].upper() == payer.upper()
    ]


def filter_by_status(events: List[Dict[str, Any]], status: str):
    status = status.lower()

    if status == "denial":
        return [e for e in events if "denial" in e["step"].lower()]

    if status == "underpayment":
        return [e for e in events if "underpayment" in e["step"].lower()]

    if status == "documentation":
        return [
            e for e in events
            if "documentation" in e["step"].lower()
            or "missing" in e["step"].lower()
            or "required" in e["step"].lower()
        ]

    if status == "appeal":
        return [
            e for e in events
            if "appeal" in e["step"].lower() or "denial" in e["step"].lower()
        ]

    return events


# ============================================================
# CLAIM SEARCH ENDPOINT
# ============================================================

@router.get("/search/{clinic_id}")
def search_claims(
    clinic_id: str,
    claim_id: str = None,
    payer: str = None,
    status: str = None
):
    """
    Search claims by claim_id, payer, or status.
    """

    events = event_dispatcher.get_events(clinic_id)

    # Apply filters
    if claim_id:
        events = filter_by_claim(events, claim_id)

    if payer:
        events = filter_by_payer(events, payer)

    if status:
        events = filter_by_status(events, status)

    return {
        "status": "success",
        "results": events,
        "count": len(events)
    }


# ============================================================
# CLAIM SUMMARY ENDPOINT
# ============================================================

@router.get("/summary/{clinic_id}/{claim_id}")
def claim_summary(clinic_id: str, claim_id: str):
    """
    Returns a summary of denial, underpayment, documentation, and appeal status.
    """

    events = filter_by_claim(event_dispatcher.get_events(clinic_id), claim_id)

    denial_count = len([e for e in events if "denial" in e["step"].lower()])
    underpay_count = len([e for e in events if "underpayment" in e["step"].lower()])
    doc_issues = len([
        e for e in events
        if "documentation" in e["step"].lower()
        or "missing" in e["step"].lower()
    ])
    appeal_ready = len([
        e for e in events
        if "appeal" in e["step"].lower() or "denial" in e["step"].lower()
    ])

    return {
        "status": "success",
        "claim_id": claim_id,
        "denials": denial_count,
        "underpayments": underpay_count,
        "documentation_issues": doc_issues,
        "appeal_ready": appeal_ready,
        "events": events
    }
