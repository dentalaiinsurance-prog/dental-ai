import redis
import json

redis_client = redis.Redis(host="redis", port=6379, db=0)

QUEUE_NAME = "claim_queue"
DLQ_NAME = "claim_dead_letter_queue"

def enqueue_claim(claim_id: str):
    redis_client.lpush(QUEUE_NAME, claim_id)

def dequeue_claim():
    item = redis_client.rpop(QUEUE_NAME)
    if item:
        return item.decode("utf-8")
    return None

def dead_letter(claim_id: str):
    redis_client.lpush(DLQ_NAME, claim_id)
