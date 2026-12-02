from schemas.appeals import AppealItem, AppealLetter
from schemas.claim_intake import ClaimIntake
from schemas.eob import EOBData
from schemas.underpayment import UnderpaymentResult

def generate_appeal_letter(claim: ClaimIntake, eob: EOBData, underpayment: UnderpaymentResult):
    items = []

    # Build appeal items from denial reasons
    for svc in eob.services:
        if svc.denial_reason:
            items.append(
                AppealItem(
                    cdt_code=svc.cdt_code,
                    denial_reason=svc.denial_reason,
                    underpaid_amount=None
                )
            )

    # Build appeal items from underpayment
    for up in underpayment.items:
        items.append(
            AppealItem(
                cdt_code=up.cdt_code,
                denial_reason=None,
                underpaid_amount=up.underpaid_amount
            )
        )

    # Build letter text
    letter_text = f"""
To: {claim.carrier_id}
Re: Appeal for Claim {claim.claim_id}

Dear Claims Review Department,

We are submitting an appeal for claim {claim.claim_id} for patient {claim.patient_id}.

The following issues were identified:

"""

    for item in items:
        if item.denial_reason:
            letter_text += f"- CDT {item.cdt_code}: Denied due to '{item.denial_reason}'.\n"
        if item.underpaid_amount:
            letter_text += f"- CDT {item.cdt_code}: Underpaid by ${item.underpaid_amount:.2f}.\n"

    letter_text += """
We request reconsideration and reprocessing of this claim. 
Please review the documentation and adjust payment accordingly.

Sincerely,
Dental Office
"""

    return AppealLetter(
        claim_id=claim.claim_id,
        carrier_id=claim.carrier_id,
        patient_id=claim.patient_id,
        provider_id=claim.provider_id,
        appeal_items=items,
        letter_text=letter_text.strip()
    )
