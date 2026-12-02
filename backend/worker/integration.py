import logging
import time
from queue import dequeue_claim, dead_letter
from auto_retry import retry_failed_claim
from retry_rules import load_retry_rules

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [WORKER] %(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

def process_claim(claim_id: str):
    """
    Placeholder for actual claim processing logic.
    Replace with your automation pipeline call.
    """
    try:
        logger.info(f"Processing claim {claim_id}")

        # Simulate processing
        time.sleep(2)

        # Simulate random failure
        if int(claim_id) % 5 == 0:
            raise Exception("Simulated processing failure")

        logger.info(f"Claim {claim_id} processed successfully")
        return True

    except Exception as e:
        logger.error(f"Error processing claim {claim_id}: {e}")
        return False

def worker_loop():
    rules = load_retry_rules()
    auto_retry_enabled = rules.get("auto_retry_enabled", True)

    while True:
        claim_id = dequeue_claim()

        if not claim_id:
            logger.info("Queue empty. Waiting...")
            time.sleep(3)
            continue

        logger.info(f"Dequeued claim {claim_id}")

        success = process_claim(claim_id)

        if not success:
            logger.warning(f"Claim {claim_id} failed. Sending to DLQ.")
            dead_letter(claim_id)

            if auto_retry_enabled:
                logger.info(f"Auto‑retry enabled. Scheduling retry for {claim_id}")
                retry_failed_claim(claim_id)

        time.sleep(1)

if __name__ == "__main__":
    worker_loop()
