import redis
import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [QUEUE] %(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

redis_client = redis.Redis(host="redis", port=6379, db=0)

QUEUE_NAME = "claim_queue"
DLQ_NAME = "claim_dead_letter_queue"

def enqueue_claim(claim_id: str):
    try:
        redis_client.lpush(QUEUE_NAME, claim_id)
        logger.info(f"Enqueued claim {claim_id}")
        return True
    except Exception as e:
        logger.error(f"Error enqueueing claim {claim_id}: {e}")
        return False

def dequeue_claim():
    try:
        claim_id = redis_client.rpop(QUEUE_NAME)
        if claim_id:
            claim_id = claim_id.decode()
            logger.info(f"Dequeued claim {claim_id}")
            return claim_id
        return None
    except Exception as e:
        logger.error(f"Error dequeuing claim: {e}")
        return None

def dead_letter(claim_id: str):
    try:
        redis_client.lpush(DLQ_NAME, claim_id)
        logger.warning(f"Moved claim {claim_id} to DLQ")
        return True
    except Exception as e:
        logger.error(f"Error moving claim {claim_id} to DLQ: {e}")
        return False

def list_dlq():
    try:
        items = redis_client.lrange(DLQ_NAME, 0, -1)
        return [i.decode() for i in items]
    except Exception as e:
        logger.error(f"Error listing DLQ: {e}")
        return []

def clear_dlq():
    try:
        redis_client.delete(DLQ_NAME)
        logger.info("DLQ cleared")
        return True
    except Exception as e:
        logger.error(f"Error clearing DLQ: {e}")
        return False
