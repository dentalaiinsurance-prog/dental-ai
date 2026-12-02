def record_insurance_response(claim_number, insurance, response_text, db):
    entry = {
        "claim_number": claim_number,
        "insurance": insurance,
        "response": response_text,
        "status": "received"
    }

    db["responses"].setdefault(claim_number, []).append(entry)

    # Update claim status
    db["claim_status"][claim_number] = f"Insurance responded: {response_text}"

    # Update timeline
    db["timeline"].setdefault(claim_number, []).append({
        "event": "Insurance Response",
        "details": response_text
    })

    return entry
