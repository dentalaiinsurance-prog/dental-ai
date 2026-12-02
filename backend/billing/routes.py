from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user

from backend.billing.schemas import CreateSubscription, SubscriptionResponse
from backend.billing.service import (
    create_stripe_customer,
    create_stripe_subscription,
    create_subscription_record
)

router = APIRouter(prefix="/billing", tags=["Billing"])


# ============================
# CREATE SUBSCRIPTION
# ============================
@router.post("/subscribe", response_model=SubscriptionResponse)
def subscribe(data: CreateSubscription, user=Depends(get_current_user), db: Session = Depends(get_db)):
    clinic = db.query(models.Clinic).filter(models.Clinic.id == data.clinic_id).first()

    if not clinic:
        raise HTTPException(status_code=404, detail="Clinic not found")

    # Create Stripe customer
    customer_id = create_stripe_customer(clinic)

    # Convert plan_id → Stripe price ID
    price_map = {
        "basic_monthly": "price_123",
        "pro_monthly": "price_456"
    }

    if data.plan_id not in price_map:
        raise HTTPException(status_code=400, detail="Invalid plan ID")

    price_id = price_map[data.plan_id]

    # Create Stripe subscription
    subscription_id = create_stripe_subscription(customer_id, price_id)

    # Save subscription in DB
    sub = create_subscription_record(db, clinic.id, customer_id, subscription_id, data.plan_id)

    return sub
