from datetime import datetime
from cdt_category_engine import enrich_claim_with_category

def merge_claim_data(
    ocr_text: str,
    eob_data: dict,
    patient_age: int,
    policy_start,
    history: dict,
    clinical: dict,
    payer: str
):
    line_items = eob_data.get("line_items", [])
    main = line_items[0] if line_items else {}

    procedure_code = main.get("procedure_code")
    tooth_number = main.get("tooth_number")
    submitted_fee = main.get("submitted_fee", 0)
    allowed_amount = main.get("allowed_amount", 0)
    paid_amount = main.get("paid_amount", 0)

    service_date = eob_data.get("service_date")
    if not service_date:
        service_date = datetime.now().date().isoformat()

    if isinstance(policy_start, str):
        policy_start_str = policy_start
    else:
        policy_start_str = policy_start.isoformat()

    used_benefits = eob_data.get("used_benefits", 0)
    estimated_benefit = paid_amount
    deductible_met = eob_data.get("deductible_met", False)

    claim = {
        "payer": payer,
        "procedure_code": procedure_code,
        "tooth_number": tooth_number,
        "patient_age": patient_age,
        "submitted_fee": submitted_fee,
        "allowed_amount": allowed_amount,
        "paid_amount": paid_amount,
        "service_date": service_date,
        "policy_start": policy_start_str,
        "history": history,
        "clinical": clinical,
        "used_benefits": used_benefits,
        "estimated_benefit": estimated_benefit,
        "deductible_met": deductible_met,
        "timeline": [
            {"time": policy_start_str, "description": "Policy start"},
            {"time": service_date, "description": "Service date"}
        ],
        "raw_ocr": ocr_text,
        "raw_eob": eob_data
    }

    claim = enrich_claim_with_category(claim)
    return claim
