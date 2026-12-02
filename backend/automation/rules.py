def detect_underpayment(data: dict):
    if "allowed_amount" in data and "paid_amount" in data:
        allowed = data["allowed_amount"]
        paid = data["paid_amount"]

        if paid < allowed:
            return {
                "issue": "Underpayment detected",
                "allowed": allowed,
                "paid": paid,
                "difference": allowed - paid
            }

    return None


def detect_denial(data: dict):
    if "paid_amount" in data and data["paid_amount"] == 0:
        return {
            "issue": "Claim denied",
            "details": "Paid amount is $0"
        }

    return None


def detect_adjustments(data: dict):
    if "adjustments" in data and len(data["adjustments"]) > 0:
        return {
            "issue": "Adjustments found",
            "adjustments": data["adjustments"]
        }

    return None
