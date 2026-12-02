from fastapi import APIRouter, HTTPException
from datetime import datetime

router = APIRouter(
    prefix="/payer-response",
    tags=["Payer Response Tracking"]
)

# Temporary in-memory storage
payer_responses = {}


@router.post("/update/{claim_id}")
def update_status(
    claim_id: str,
    status: str,
    payer: str = "Unknown"
):
    payer_responses[claim_id] = {
        "claim_id": claim_id,
        "payer": payer,
        "status": status,
        "updated_at": datetime.utcnow().isoformat()
    }

    return {
        "message": "Status updated",
        "claim_id": claim_id,
        "payer": payer,
        "status": status
    }


@router.get("/{claim_id}")
def get_claim_status(claim_id: str):

    record = payer_responses.get(claim_id)

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    return record


@router.get("/all")
def get_all_statuses():
    return list(payer_responses.values())


@router.post("/received/{claim_id}")
def mark_received(
    claim_id: str,
    payer: str = "Unknown"
):
    payer_responses[claim_id] = {
        "claim_id": claim_id,
        "payer": payer,
        "status": "Received",
        "updated_at": datetime.utcnow().isoformat()
    }

    return payer_responses[claim_id]


@router.post("/in-review/{claim_id}")
def mark_in_review(
    claim_id: str,
    payer: str = "Unknown"
):
    payer_responses[claim_id] = {
        "claim_id": claim_id,
        "payer": payer,
        "status": "In Review",
        "updated_at": datetime.utcnow().isoformat()
    }

    return payer_responses[claim_id]


@router.post("/pending-docs/{claim_id}")
def mark_pending_docs(
    claim_id: str,
    payer: str = "Unknown"
):
    payer_responses[claim_id] = {
        "claim_id": claim_id,
        "payer": payer,
        "status": "Pending Documentation",
        "updated_at": datetime.utcnow().isoformat()
    }

    return payer_responses[claim_id]


@router.post("/denied/{claim_id}")
def mark_denied(
    claim_id: str,
    payer: str = "Unknown"
):
    payer_responses[claim_id] = {
        "claim_id": claim_id,
        "payer": payer,
        "status": "Denied",
        "updated_at": datetime.utcnow().isoformat()
    }

    return payer_responses[claim_id]


@router.post("/paid/{claim_id}")
def mark_paid(
    claim_id: str,
    payer: str = "Unknown"
):
    payer_responses[claim_id] = {
        "claim_id": claim_id,
        "payer": payer,
        "status": "Paid",
        "updated_at": datetime.utcnow().isoformat()
    }

    return payer_responses[claim_id]


@router.post("/closed/{claim_id}")
def mark_closed(
    claim_id: str,
    payer: str = "Unknown"
):
    payer_responses[claim_id] = {
        "claim_id": claim_id,
        "payer": payer,
        "status": "Closed",
        "updated_at": datetime.utcnow().isoformat()
    }

    return payer_responses[claim_id]