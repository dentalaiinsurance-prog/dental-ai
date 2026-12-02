from pydantic import BaseModel
from typing import List

class UnderpaymentItem(BaseModel):
    cdt_code: str
    charged_fee: float
    allowed_fee: float
    paid_amount: float
    underpaid_amount: float

class UnderpaymentResult(BaseModel):
    claim_id: str
    total_underpaid: float
    items: List[UnderpaymentItem]
