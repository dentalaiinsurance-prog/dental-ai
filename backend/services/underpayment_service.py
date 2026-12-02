def detect_underpayments(claim_json):
    errors = []

    for proc in claim_json.get("procedures", []):
        code = proc.get("cdt_code")
        allowed = proc.get("allowed", 0.0)
        paid = proc.get("insurance_portion", 0.0)
        fee = proc.get("fee", 0.0)
        patient = proc.get("patient_portion", 0.0)

        # Underpayment: insurance paid less than allowed
        if paid < allowed:
            diff = allowed - paid
            errors.append(
                {
                    "code": code,
                    "type": "Underpayment",
                    "message": f"Insurance short by ${diff:.2f}"
                }
            )

        # Denial: allowed = 0 and paid = 0
        if allowed == 0 and paid == 0:
            errors.append(
                {
                    "code": code,
                    "type": "Denial",
                    "message": "Procedure denied — no allowed amount"
                }
            )

        # Patient overcharge
        expected_patient = fee - paid
        if patient > expected_patient:
            diff = patient - expected_patient
            errors.append(
                {
                    "code": code,
                    "type": "Patient Overcharge",
                    "message": f"Patient overcharged by ${diff:.2f}"
                }
            )

    return errors
