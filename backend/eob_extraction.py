import random
import time

def extract_eob_from_pdf(file_path: str):
    """
    Placeholder EOB extraction.
    Replace with your real OCR → parser → structured EOB pipeline.
    """

    # Simulate OCR delay
    time.sleep(1)

    # Fake extracted data
    return {
        "file_path": file_path,
        "claim_id": str(random.randint(1000, 9999)),
        "paid_amount": random.randint(400, 1500),
        "allowed_amount": random.randint(500, 1600),
        "denials": ["Missing clinical notes"] if random.random() < 0.3 else []
    }
