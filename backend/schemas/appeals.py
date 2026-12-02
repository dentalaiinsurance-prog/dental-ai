from pydantic import BaseModel
from typing import List, Optional

class AppealItem(BaseModel):
    cdt_code: str
    denial_reason: Optional[str]
    underpaid_amount: Optional[float]

class AppealLetter(BaseModel):
    claim_id: str
    carrier_id: str
    patient_id: str
    provider_id: str
    appeal_items: List[AppealItem]
    letter_text: str
