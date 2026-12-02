from typing import List, Dict, Any
from datetime import datetime

def generate_appeal_letter(
    claim: Dict[str, Any],
    eob: Dict[str, Any],
    rules: List[Dict[str, Any]],
    underpayments: List[Dict[str, Any]]
) -> str:
    """
    Simple appeal letter generator.
    You can later customize per payer, per denial reason, etc.
    """

    patient_age = claim.get("patient_age")
    payer = claim.get("payer")
    procedure_code = claim.get("procedure_code")
    tooth_number = claim.get("tooth_number")
    service_date = claim.get("service_date")
    submitted_fee = claim.get("submitted_fee")
    allowed_amount = claim.get("allowed_amount")
    paid_amount = claim.get("paid_amount")

    today = datetime.now().strftime("%Y-%m-%d")

    rule_lines = []
    for r in rules:
        rule_lines.append(f"- {r['code']}: {r['message']}")

    underpayment_lines = []
    for u in underpayments:
        underpayment_lines.append(f"- {u['procedure_code']}: {u['message']}")

    letter = f"""
{today}

Appeals Department
{payer}

Re: Appeal for claim involving procedure {procedure_code} on tooth {tooth_number or '-'}
Service date: {service_date}
Patient age: {patient_age}

To Whom It May Concern,

I am writing to formally appeal the adjudication of the above-referenced claim.

The submitted fee for this procedure was ${submitted_fee:.2f}, with an allowed amount of ${allowed_amount:.2f}
and a paid amount of ${paid_amount:.2f}. Based on the plan provisions and clinical documentation, we believe
this claim should be reconsidered.

Plan rule considerations:
{chr(10).join(rule_lines) if rule_lines else "None identified."}

Underpayment considerations:
{chr(10).join(underpayment_lines) if underpayment_lines else "None identified."}

We respectfully request that you review this claim in light of the clinical necessity and the plan's stated
benefits. If additional documentation is required (such as radiographs, perio charting, narratives, or
treatment notes), please inform us and we will provide it promptly.

Thank you for your time and reconsideration.

Sincerely,

[Provider Name]
[Practice Name]
[Contact Information]
"""

    return letter.strip()
