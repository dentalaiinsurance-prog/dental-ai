from datetime import datetime

APPEALS = []

def record_appeal(claim_id: str, payer: str, letter: str):
    entry = {
        "claim_id": claim_id,
        "payer": payer,
        "letter": letter,
        "created_at": datetime.now().isoformat(),
        "status": "submitted"
    }
    APPEALS.append(entry)
    return entry

def list_appeals():
    return APPEALS
