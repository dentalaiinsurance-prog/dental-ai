import json
from sqlalchemy.orm import Session

from backend.db import models
from backend.automation.rules import (
    detect_underpayment,
    detect_denial,
    detect_adjustments
)


# ============================
# RUN AUTOMATION ENGINE
# ============================
def run_automation_on_eob(claim: models.Claim, eob: models.EOB, db: Session):
    extracted = json.loads(eob.extracted_data)
    results = []

    # Underpayment
    underpayment = detect_underpayment(extracted)
    if underpayment:
        results.append(underpayment)
        save_result(db, claim.id, "underpayment", underpayment)

    # Denial
    denial = detect_denial(extracted)
    if denial:
        results.append(denial)
        save_result(db, claim.id, "denial", denial)

    # Adjustments
    adjustments = detect_adjustments(extracted)
    if adjustments:
        results.append(adjustments)
        save_result(db, claim.id, "adjustment", adjustments)

    return results


# ============================
# SAVE AUTOMATION RESULT
# ============================
def save_result(db: Session, claim_id: int, result_type: str, details: dict):
    result = models.AutomationResult(
        claim_id=claim_id,
        result_type=result_type,
        details=json.dumps(details)
    )
    db.add(result)
    db.commit()
    db.refresh(result)
