from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class AdminClinic(BaseModel):
    id: int
    name: str
    email: Optional[str]

    class Config:
        orm_mode = True


class AdminUser(BaseModel):
    id: int
    email: str
    active_clinic_id: Optional[int]

    class Config:
        orm_mode = True


class AdminSubscription(BaseModel):
    id: int
    clinic_id: int
    plan_id: str
    stripe_customer_id: str
    stripe_subscription_id: str

    class Config:
        orm_mode = True


class AdminClaim(BaseModel):
    id: int
    patient_id: int
    status: str
    created_at: datetime

    class Config:
        orm_mode = True
