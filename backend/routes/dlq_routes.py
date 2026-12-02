from fastapi import APIRouter
from queue import redis_client, DLQ_NAME

router = APIRouter(prefix="/dlq", tags=["dead_letter_queue"])

@router.get("/list")
async def list_dlq():
    items = redis_client.lrange(DLQ_NAME, 0, -1)
    decoded = [i.decode("utf-8") for i in items]
    return {"status": "ok", "dead_letter_queue": decoded}

@router.delete("/clear")
async def clear_dlq():
    redis_client.delete(DLQ_NAME)
    return {"status": "ok", "message": "DLQ cleared"}
