from fastapi import APIRouter
from queue_glue import enqueue_claim, dequeue_claim, list_dlq, clear_dlq, dead_letter

router = APIRouter(prefix="/queue", tags=["queue"])

@router.post("/enqueue/{claim_id}")
async def enqueue(claim_id: str):
    ok = enqueue_claim(claim_id)
    return {"status": "ok" if ok else "error", "claim_id": claim_id}

@router.get("/dequeue")
async def dequeue():
    claim_id = dequeue_claim()
    return {"status": "ok", "claim_id": claim_id}

@router.get("/dlq/list")
async def dlq_list():
    items = list_dlq()
    return {"status": "ok", "dead_letter_queue": items}

@router.delete("/dlq/clear")
async def dlq_clear():
    ok = clear_dlq()
    return {"status": "ok" if ok else "error"}

@router.post("/dlq/add/{claim_id}")
async def dlq_add(claim_id: str):
    ok = dead_letter(claim_id)
    return {"status": "ok" if ok else "error", "claim_id": claim_id}
