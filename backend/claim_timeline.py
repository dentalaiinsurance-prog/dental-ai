from datetime import datetime
from typing import List, Dict, Any

def build_claim_timeline(parsed: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Build a chronological timeline of claim events based on parsed EOB data.
    """

    timeline = []

    # 1. Claim submitted (we assume date_of_service is the submission date for now)
    if parsed.get("date_of_service"):
        timeline.append({
            "event": "Claim Submitted",
            "date": parsed["date_of_service"],
            "details": f"Claim ID {parsed.get('claim_id')}"
        })

    # 2. Claim processed
    timeline.append({
        "event": "Claim Processed",
        "date": parsed.get("date_of_service", "Unknown"),
        "details": f"Procedure {parsed.get('procedure_code')} – {parsed.get('procedure_description')}"
    })

    # 3. Allowed amount determined
    if parsed.get("allowed_amount") is not None:
        timeline.append({
            "event": "Allowed Amount Determined",
            "date": parsed.get("date_of_service", "Unknown"),
            "details": f"Allowed: ${parsed['allowed_amount']:.2f}"
        })

    # 4. Payment posted
    if parsed.get("paid_amount") is not None:
        timeline.append({
            "event": "Payment Posted",
            "date": parsed.get("date_of_service", "Unknown"),
            "details": f"Paid: ${parsed['paid_amount']:.2f}"
        })

    # 5. Denial reason (if any)
    denial = parsed.get("denial_reason")
    if denial and denial.lower() != "none":
        timeline.append({
            "event": "Denial Noted",
            "date": parsed.get("date_of_service", "Unknown"),
            "details": denial
        })

    # 6. Final status
    final_status = "Paid" if parsed.get("paid_amount", 0) > 0 else "Denied"
    timeline.append({
        "event": "Final Status",
        "date": parsed.get("date_of_service", "Unknown"),
        "details": final_status
    })

    return timeline
