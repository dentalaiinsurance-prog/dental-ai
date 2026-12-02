from fastapi import APIRouter
from datetime import datetime

from ocr_processor import process_pdf
from eob_extractor import extract_eob_data
from claim_merger import merge_claim_data
from rules_engine import load_rules, evaluate_claim


router = APIRouter(prefix="/claim", tags=["Claim Summary"])


@router.post("/summary")
def claim_summary(
    pdf_path: str,
    eob_path: str,
    payer: str,
    patient_age: int,
    policy_start: datetime,
    history: dict,
    clinical: dict
):
    """
    Full claim summary pipeline:
    1. OCR the PDF
    2. Extract EOB data
    3. Merge claim + EOB
    4. Load payer rules
    5. Evaluate claim against rules
    """

    # 1. OCR text
    try:
        ocr_text = process_pdf(pdf_path)
    except Exception as e:
        return {
            "success": False,
            "error": f"OCR failed: {e}"
        }

    # 2. Extract EOB data
    try:
        eob_data = extract_eob_data(eob_path)
    except Exception as e:
        return {
            "success": False,
            "error": f"EOB extraction failed: {e}"
        }

    # 3. Merge claim data
    try:
        claim_data = merge_claim_data(
            ocr_text=ocr_text,
            eob_data=eob_data,
            patient_age=patient_age,
            policy_start=policy_start,
            history=history,
            clinical=clinical,
            payer=payer
        )
    except Exception as e:
        return {
            "success": False,
            "error": f"Claim merge failed: {e}"
        }

    # 4. Load payer rules
    rules = load_rules(payer)

    # 5. Evaluate claim against rules
    violations = evaluate_claim(claim_data, eob_data, rules)

    # 6. Return full summary
    return {
        "success": True,
        "payer": payer,
        "claim": claim_data,
        "eob": eob_data,
        "violations": violations,
        "message": "Claim summary generated successfully"
    }
