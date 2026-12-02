from dotenv import load_dotenv
import os
import stripe

load_dotenv()

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

try:
    account = stripe.Account.retrieve()
    print("✅ Stripe Connected")
    print("Account ID:", account.id)
except Exception as e:
    print("❌ Error:", e)