from services.claim_status_service import update_claim_status
from services.underpayment_service import detect_underpayment
from services.appeal_service import generate_appeal_letter

def post_payment_from_era(claim, db):
    claim_number = claim["claim_number"]
    payment = claim["payment"]
    patient_resp = claim["patient_responsibility"]
    procedures = claim["procedures"]

    # Update ledger
    db["ledger"][claim_number] = {
        "payment": payment,
        "patient_responsibility": patient_resp,
        "procedures": procedures
    }

    # Update claim status
    status = update_claim_status(claim_number, payment, patient_resp)
    db["claim_status"][claim_number] = status

    # Underpayment detection
    issues = detect_underpayment(procedures)
    db["underpayments"][claim_number] = issues

    # Auto appeal letter
    if issues:
        letter = generate_appeal_letter(
            {"claim_number": claim_number},
            issues
        )
        db["appeals"][claim_number] = letter

    # Timeline update
    db["timeline"].setdefault(claim_number, []).append({
        "event": "Payment Posted",
        "amount": payment,
        "status": status
    })

    return {
        "claim_number": claim_number,
        "status": status,
        "issues": issues,
        "appeal_letter": db["appeals"].get(claim_number, None)
    }
