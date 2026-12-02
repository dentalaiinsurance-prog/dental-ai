import os
import json
from datetime import datetime

from rules_engine import load_rules, evaluate_claim
from eob_extractor import extract_eob_data
from claim_merger import merge_claim_data
from ocr_processor import process_pdf


def process_eob(pdf_path: str, payer: str, patient_age: int, policy_start: datetime,
                history: dict, clinical: dict):
    """
    Full EOB processing pipeline:
    1. OCR the PDF
    2. Extract EOB data
    3. Merge claim + EOB
    4. Load payer rules
    5. Evaluate claim against rules
    """

    if not os.path.exists(pdf_path):
        return {
            "error": f"EOB file not found: {pdf_path}",
            "success": False
        }

    # 1. OCR text
    try:
        ocr_text = process_pdf(pdf_path)
    except Exception as e:
        return {
            "error": f"OCR failed: {e}",
            "success": False
        }

    # 2. Extract EOB data
    try:
        eob_data = extract_eob_data(pdf_path)
    except Exception as e:
        return {
            "error": f"EOB extraction failed: {e}",
            "success": False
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
            "error": f"Claim merge failed: {e}",
            "success": False
        }

    # 4. Load payer rules
    rules = load_rules(payer)

    # 5. Evaluate claim against rules
    violations = evaluate_claim(claim_data, eob_data, rules)

    # 6. Return full result
    return {
        "success": True,
        "payer": payer,
        "claim": claim_data,
        "eob": eob_data,
        "violations": violations,
        "message": "EOB processed successfully"
    }
