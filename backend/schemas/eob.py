from pydantic import BaseModel
from typing import Optional, List

class EOBServiceLine(BaseModel):
    cdt_code: str
    charged_fee: float
    allowed_fee: float
    paid_amount: float
    denial_reason: Optional[str] = None

class EOBData(BaseModel):
    claim_id: str
    carrier_id: str
    total_charged: float
    total_allowed: float
    total_paid: float
    adjustments: Optional[str] = None
    services: List[EOBServiceLine]
