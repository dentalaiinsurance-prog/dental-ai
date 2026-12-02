import stripe
from sqlalchemy.orm import Session
from backend.db import models

# Set your Stripe secret key
stripe.api_key = "YOUR_STRIPE_SECRET_KEY"


def create_stripe_customer(clinic: models.Clinic):
    customer = stripe.Customer.create(
        name=clinic.name,
        email=clinic.email or "no-email@placeholder.com"
    )
    return customer.id


def create_stripe_subscription(customer_id: str, price_id: str):
    subscription = stripe.Subscription.create(
        customer=customer_id,
        items=[{"price": price_id}]
    )
    return subscription.id


def create_subscription_record(db: Session, clinic_id: int, customer_id: str, subscription_id: str, plan_id: str):
    sub = models.Subscription(
        clinic_id=clinic_id,
        stripe_customer_id=customer_id,
        stripe_subscription_id=subscription_id,
        plan_id=plan_id
    )
    db.add(sub)
    db.commit()
    db.refresh(sub)
    return sub
