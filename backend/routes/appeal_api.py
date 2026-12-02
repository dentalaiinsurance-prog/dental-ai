from fastapi import APIRouter

router = APIRouter(
    prefix="/appeal",
    tags=["Appeal Generator"]
)

@router.post("/generate")
def generate_appeal(payload: dict):

    claim = payload.get("claim", {})
    eob = payload.get("eob", {})
    underpayments = payload.get("underpayments", {})

    claim_id = claim.get("claim_id", "UNKNOWN")

    total_underpaid = underpayments.get(
        "total_underpaid",
        0
    )

    letter = f"""
APPEAL LETTER

Claim ID: {claim_id}

This appeal is being submitted regarding an underpaid claim.

Based on our review of the Explanation of Benefits and claim processing results,
the claim appears to have been underpaid.

Total Underpayment: ${total_underpaid}

We respectfully request reconsideration of this claim and reprocessing based on
the submitted supporting documentation.

Sincerely,

Dental AI Appeal System
""".strip()

    return {
        "claim_id": claim_id,
        "appeal_generated": True,
        "appeal_letter": letter
    }