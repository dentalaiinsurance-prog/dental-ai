def detect_underpayment(claim_data: dict):

    allowed_amount = float(
        claim_data.get("total_allowed_amount", 0)
    )

    paid_amount = float(
        claim_data.get("total_paid_amount", 0)
    )

    difference = round(
        allowed_amount - paid_amount,
        2
    )

    underpaid = difference > 0

    return {
        "underpaid": underpaid,
        "allowed_amount": allowed_amount,
        "paid_amount": paid_amount,
        "difference": difference,
        "recommendation": (
            "Review claim for potential underpayment"
            if underpaid
            else "No underpayment detected"
        )
    }