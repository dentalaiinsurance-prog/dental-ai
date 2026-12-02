from typing import Dict, Any

def detect_underpayment(parsed: Dict[str, Any], tolerance: float = 0.01) -> Dict[str, Any]:
    """
    Detects underpayment based on allowed vs paid amounts.

    parsed: dict from parse_eob(...)
        expected keys:
            - allowed_amount (float or None)
            - paid_amount (float or None)
            - claim_id (str or None)
            - procedure_code (str or None)

    tolerance: small float to ignore rounding noise (e.g., 0.01 = 1 cent)

    Returns a dict like:
    {
        "is_underpaid": bool,
        "expected": float | None,
        "paid": float | None,
        "difference": float | None,
        "reason": str
    }
    """

    allowed = parsed.get("allowed_amount")
    paid = parsed.get("paid_amount")

    # If we don't have both numbers, we can't judge underpayment
    if allowed is None or paid is None:
        return {
            "is_underpaid": False,
            "expected": allowed,
            "paid": paid,
            "difference": None,
            "reason": "Insufficient data: missing allowed or paid amount."
        }

    difference = allowed - paid

    if difference > tolerance:
        reason = (
            f"Underpayment detected: allowed ${allowed:.2f}, paid ${paid:.2f}, "
            f"short by ${difference:.2f}."
        )
        return {
            "is_underpaid": True,
            "expected": allowed,
            "paid": paid,
            "difference": difference,
            "reason": reason
        }
    else:
        return {
            "is_underpaid": False,
            "expected": allowed,
            "paid": paid,
            "difference": difference,
            "reason": "Payment matches or exceeds allowed amount within tolerance."
        }
