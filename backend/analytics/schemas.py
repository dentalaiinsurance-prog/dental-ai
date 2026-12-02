from pydantic import BaseModel
from typing import List


class Metric(BaseModel):
    name: str
    value: float


class AnalyticsResponse(BaseModel):
    clinic_id: int
    total_claims: int
    total_underpayments: int
    total_denials: int
    total_adjustments: int
    underpayment_amount: float
    adjustment_amount: float
    metrics: List[Metric]
