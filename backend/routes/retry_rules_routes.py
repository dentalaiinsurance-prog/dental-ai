from fastapi import APIRouter
from retry_rules import load_retry_rules, update_retry_rules

router = APIRouter(prefix="/retry-rules", tags=["retry_rules"])

@router.get("/get")
async def get_rules():
    return {"status": "ok", "rules": load_retry_rules()}

@router.post("/update")
async def update_rules(rules: dict):
    updated = update_retry_rules(rules)
    return {"status": "ok", "updated": updated}
