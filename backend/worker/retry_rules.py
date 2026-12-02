import time
import logging
from retry_rules import load_retry_rules, get_retry_count, increment_retry_count, clear_retry_count
from queue_glue import enqueue_claim

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [RETRY] %(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

def retry_failed_claim(claim_id: str):
    rules = load_retry_rules()
    max_retries = rules.get("max_retries", 3)
    delay = rules.get("retry_delay_seconds", 30)

    current_count = get_retry_count(claim_id)

    if current_count >= max_retries:
        logger.warning(f"Claim {claim_id} reached max retries ({max_retries}). No further retries.")
        return False

    increment_retry_count(claim_id)
    logger.info(f"Retry #{current_count + 1} scheduled for claim {claim_id} after {delay} seconds")

    time.sleep(delay)

    enqueue_claim(claim_id)
    logger.info(f"Claim {claim_id} re‑enqueued for retry")

    return True

def reset_retry(claim_id: str):
    clear_retry_count(claim_id)
    logger.info(f"Retry count reset for claim {claim_id}")
