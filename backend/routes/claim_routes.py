from fastapi import APIRouter
from claim_storage import save_claim, get_claim, list_claims

router = APIRouter(prefix="/claims", tags=["claims"])

@router.post("/save")
async def save(claim: dict):
    try:
        save_claim(claim)
        return {"status": "ok", "claim_id": claim.get("claim_id")}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@router.get("/get/{claim_id}")
async def get(claim_id: str):
    try:
        data = get_claim(claim_id)
        if not data:
            return {"status": "error", "message": "Claim not found"}
        return {"status": "ok", "claim": data}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@router.get("/list")
async def list_all():
    try:
        claims = list_claims()
        return {"status": "ok", "claims": claims}
    except Exception as e:
        return {"status": "error", "message": str(e)}
