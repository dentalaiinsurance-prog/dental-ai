from datetime import datetime
from typing import Dict, Any


def generate_appeal_letter(parsed: Dict[str, Any], denial_prediction: Dict[str, Any]) -> str:
    """
    Generates a professional appeal letter based on parsed EOB data
    and denial prediction reasons.
    """

    patient = parsed.get("patient", "Unknown Patient")
    claim_id = parsed.get("claim_id", "Unknown Claim ID")
    procedure = parsed.get("procedure_code", "Unknown Procedure")
    description = parsed.get("procedure_description", "")
    dos = parsed.get("date_of_service", "Unknown Date")
    allowed = parsed.get("allowed_amount", 0)
    paid = parsed.get("paid_amount", 0)
    denial_reason = parsed.get("denial_reason", "None")

    risk_level = denial_prediction.get("risk_level", "LOW")
    reasons = denial_prediction.get("reasons", [])

    today = datetime.now().strftime("%m/%d/%Y")

    letter = f"""
{today}

To Whom It May Concern,

Re: Appeal for Claim {claim_id} – {patient}

I am writing to formally appeal the determination made for the above claim.
The procedure in question, {procedure} ({description}), performed on {dos},
was reimbursed at ${paid:.2f} despite an allowed amount of ${allowed:.2f}.

Denial Reason Provided:
{denial_reason}

Based on our review, the claim appears to have been incorrectly processed.
Below are the contributing factors identified by our automated analysis:

"""

    for r in reasons:
        letter += f"- {r}\n"

    letter += f"""

Given the above findings and the medical necessity of the procedure,
we respectfully request a reconsideration and adjustment of the payment.

Please review this appeal and provide an updated determination.

Thank you for your time and attention.

Sincerely,
Dental AI Automated Appeals System
"""

    return letter.strip()
