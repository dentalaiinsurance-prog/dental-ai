from schemas.underpayment import UnderpaymentItem, UnderpaymentResult
from schemas.eob import EOBData

def check_underpayment(eob: EOBData) -> UnderpaymentResult:
    items = []
    total_underpaid = 0.0

    for svc in eob.services:
        underpaid = svc.allowed_fee - svc.paid_amount
        if underpaid > 0:
            items.append(
                UnderpaymentItem(
                    cdt_code=svc.cdt_code,
                    charged_fee=svc.charged_fee,
                    allowed_fee=svc.allowed_fee,
                    paid_amount=svc.paid_amount,
                    underpaid_amount=underpaid
                )
            )
            total_underpaid += underpaid

    return UnderpaymentResult(
        claim_id=eob.claim_id,
        total_underpaid=total_underpaid,
        items=items
    )
