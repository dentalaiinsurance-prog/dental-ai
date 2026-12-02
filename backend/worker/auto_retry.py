import time
import logging
import requests
from retry_rules import load_retry_rules, get_retry_count, increment_retry_count, clear_retry_count
from queue import enqueue_claim, dead_letter

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [AUTO‑RETRY] %(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

BACKEND_URL = "http://backend:8000"

def retry_failed_claim(claim_id: str):
    rules = load_retry_rules()

    if not rules.get("auto_retry_enabled", True):
        logger.info(f"Auto‑retry disabled. Skipping {claim_id}")
        return

    retry_count = get_retry_count(claim_id)
    max_retries = rules.get("max_retries", 3)

    if retry_count >= max_retries:
        logger.error(f"Claim {claim_id} exceeded max retries. Keeping in DLQ.")
        return

    increment_retry_count(claim_id)
    logger.info(f"Retrying claim {claim_id} (attempt {retry_count + 1}/{max_retries})")

    enqueue_claim(claim_id)

def auto_retry_loop():
    rules = load_retry_rules()
    delay = rules.get("retry_delay_seconds", 30)

    while True:
        try:
            r = requests.get(f"{BACKEND_URL}/dlq/list")
            items = r.json().get("dead_letter_queue", [])

            if items:
                logger.info(f"Found {len(items)} failed claims. Checking retry rules...")
                for claim_id in items:
                    retry_failed_claim(claim_id)
            else:
                logger.info("DLQ empty. Nothing to retry.")

        except Exception as e:
            logger.error(f"Auto‑retry error: {e}")

        time.sleep(delay)

if __name__ == "__main__":
    auto_retry_loop()
