import time
import requests
import logging
from queue import dequeue_claim, dead_letter

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [WORKER] %(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

BACKEND_URL = "http://backend:8000"

def wait_for_backend():
    while True:
        try:
            r = requests.get(f"{BACKEND_URL}/health", timeout=3)
            if r.status_code == 200:
                logger.info("Backend is healthy. Starting queue worker.")
                return
        except Exception:
            logger.info("Backend not ready yet...")
        time.sleep(3)

def process_claim(claim_id: str):
    try:
        r = requests.post(f"{BACKEND_URL}/automation/run/{claim_id}", timeout=20)
        if r.status_code == 200:
            logger.info(f"Automation completed for claim {claim_id}")
        else:
            logger.error(f"Automation failed for {claim_id}, sending to DLQ")
            dead_letter(claim_id)
    except Exception as e:
        logger.error(f"Worker error for {claim_id}: {e}")
        dead_letter(claim_id)

def run_queue_worker():
    while True:
        claim_id = dequeue_claim()
        if claim_id:
            logger.info(f"Processing claim from queue: {claim_id}")
            process_claim(claim_id)
        else:
            logger.info("Queue empty, waiting...")
            time.sleep(5)

if __name__ == "__main__":
    wait_for_backend()
    run_queue_worker()
