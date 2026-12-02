from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from datetime import datetime

from backend.db.database import SessionLocal
from backend.db.subscription_model import Subscription

import stripe
import os

load_dotenv()

router = APIRouter(
    prefix="/billing",
    tags=["Billing"]
)

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

PRICE_ID = "price_1UUyzcEIaxlWyArN4TIFtmTu"


@router.post("/create-checkout-session")
def create_checkout_session(user_id: int):

    try:

        session = stripe.checkout.Session.create(
            mode="subscription",

            client_reference_id=str(user_id),

            line_items=[
                {
                    "price": PRICE_ID,
                    "quantity": 1
                }
            ],

            success_url="http://localhost:8501?success=true",

            cancel_url="http://localhost:8501?cancelled=true",
        )

        return {
            "checkout_url": session.url
        }

    except Exception as e:

        print("\n" + "=" * 60)
        print("STRIPE ERROR")
        print("=" * 60)
        print(str(e))
        print("=" * 60 + "\n")

        return JSONResponse(
            status_code=500,
            content={
                "error": str(e)
            }
        )


@router.post("/webhook")
async def stripe_webhook(request: Request):

    payload = await request.body()

    sig_header = request.headers.get(
        "stripe-signature"
    )

    try:

        event = stripe.Webhook.construct_event(
            payload,
            sig_header,
            os.getenv("STRIPE_WEBHOOK_SECRET")
        )

    except ValueError:

        return JSONResponse(
            status_code=400,
            content={"error": "Invalid payload"}
        )

    except stripe.error.SignatureVerificationError:

        return JSONResponse(
            status_code=400,
            content={"error": "Invalid signature"}
        )

    #
    # CHECKOUT COMPLETED
    #
    if event["type"] == "checkout.session.completed":

        session = event["data"]["object"]

        db = SessionLocal()

        try:

            customer_id = session.customer

            subscription_id = session.subscription

            user_id = int(
                session.client_reference_id
            )

            existing = (
                db.query(Subscription)
                .filter(
                    Subscription.stripe_customer_id == customer_id
                )
                .first()
            )

            if not existing:

                new_subscription = Subscription(
                    user_id=user_id,
                    stripe_customer_id=customer_id,
                    stripe_subscription_id=subscription_id,
                    plan_name="Professional",
                    status="active",
                    created_at=datetime.utcnow(),
                    updated_at=datetime.utcnow()
                )

                db.add(new_subscription)

                db.commit()

                print("✅ Subscription Saved")

        except Exception as e:

            print("WEBHOOK ERROR:")
            print(str(e))
            raise

        finally:

            db.close()

    #
    # SUBSCRIPTION CREATED
    #
    elif event["type"] == "customer.subscription.created":

        subscription = event["data"]["object"]

        print("✅ Subscription Created")

        print(subscription.id)

    #
    # SUBSCRIPTION UPDATED
    #
    elif event["type"] == "customer.subscription.updated":

        stripe_subscription_id = (
            event["data"]["object"]["id"]
        )

        status = (
            event["data"]["object"]["status"]
        )

        db = SessionLocal()

        try:

            record = (
                db.query(Subscription)
                .filter(
                    Subscription.stripe_subscription_id
                    == stripe_subscription_id
                )
                .first()
            )

            if record:

                record.status = status

                record.updated_at = (
                    datetime.utcnow()
                )

                db.commit()

        finally:

            db.close()

    #
    # SUBSCRIPTION CANCELLED
    #
    elif event["type"] == "customer.subscription.deleted":

        stripe_subscription_id = (
            event["data"]["object"]["id"]
        )

        db = SessionLocal()

        try:

            record = (
                db.query(Subscription)
                .filter(
                    Subscription.stripe_subscription_id
                    == stripe_subscription_id
                )
                .first()
            )

            if record:

                record.status = "cancelled"

                record.updated_at = (
                    datetime.utcnow()
                )

                db.commit()

        finally:

            db.close()

    #
    # INVOICE PAID
    #
    elif event["type"] == "invoice.paid":

        print("✅ Invoice Paid")

    #
    # PAYMENT FAILED
    #
    elif event["type"] == "invoice.payment_failed":

        print("❌ Invoice Payment Failed")

    return {
        "status": "success"
    }