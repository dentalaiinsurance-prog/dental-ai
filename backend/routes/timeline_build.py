from fastapi import APIRouter
from routes.claims_intake import CLAIM_STORE
from routes.eob_extract import EOB_STORE
from services.timeline_engine import build_timeline

router = APIRouter(prefix="/timeline", tags=["timeline"])

@router.get("/build/{claim_id}")
async def build_claim_timeline(claim_id: str):
    claim = CLAIM_STORE.get(claim_id)
    eob = EOB_STORE.get(claim_id)

    if not claim:
        return {"status": "not_found", "message": "Claim not found"}

    timeline = build_timeline(
        claim=claim,
        eob=eob,
        rule_violations=None,
        underpayment=None,
        appeal=None
    )

    return {
        "status": "ok",
        "timeline": timeline
    }
