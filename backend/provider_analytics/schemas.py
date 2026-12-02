from pydantic import BaseModel
from typing import List


class ProviderMetric(BaseModel):
    name: str
    value: float


class ProviderAnalyticsResponse(BaseModel):
    provider_id: int
    provider_name: str
    total_claims: int
    total_underpayments: int
    total_denials: int
    total_adjustments: int
    underpayment_amount: float
    adjustment_amount: float
    metrics: List[ProviderMetric]
