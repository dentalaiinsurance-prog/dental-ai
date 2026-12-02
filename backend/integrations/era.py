import os
import json
from datetime import datetime

from rules_engine import load_rules, evaluate_claim
from claim_merger import merge_claim_data
from ocr_processor import process_pdf
from era_extractor import extract_era_data


def process_era(era_path: str, payer: str, patient_age: int, policy_start: datetime,
                history: dict, clinical: dict):
    """
    Full ERA processing pipeline:
    1. Validate file
    2. Extract ERA data
    3. Merge claim + ERA
    4. Load payer rules
    5. Evaluate claim against rules
    """

    if not os.path.exists(era_path):
        return {
            "error": f"ERA file not found: {era_path}",
            "success": False
        }

    # 1. Extract ERA data
    try:
        era_data = extract_era_data(era_path)
    except Exception as e:
        return {
            "error": f"ERA extraction failed: {e}",
            "success": False
        }

    # 2. Merge claim data
    try:
        claim_data = merge_claim_data(
            ocr_text="",                 # ERA does not require OCR
            eob_data=era_data,           # treat ERA as financial data source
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

    # 3. Load payer rules
    rules = load_rules(payer)

    # 4. Evaluate claim against rules
    violations = evaluate_claim(claim_data, era_data, rules)

    # 5. Return full result
    return {
        "success": True,
        "payer": payer,
        "claim": claim_data,
        "era": era_data,
        "violations": violations,
        "message": "ERA processed successfully"
    }
