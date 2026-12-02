from fastapi import APIRouter
from services.claim_matcher import ClaimMatcher

router = APIRouter()

@router.post("/match")
async def match_claim(claim_json: dict, eob_json: dict):
    matcher = ClaimMatcher(claim_json, eob_json)
    result = matcher.run()
    return result
