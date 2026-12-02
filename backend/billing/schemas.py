from pydantic import BaseModel


class CreateSubscription(BaseModel):
    clinic_id: int
    plan_id: str  # e.g. "basic_monthly", "pro_monthly"


class SubscriptionResponse(BaseModel):
    id: int
    clinic_id: int
    stripe_customer_id: str
    stripe_subscription_id: str
    plan_id: str

    class Config:
        orm_mode = True
