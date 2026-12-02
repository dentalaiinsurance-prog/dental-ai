import streamlit as st
import requests
import webbrowser

from frontend.config import API_URL

st.set_page_config(
    page_title="Billing",
    layout="wide"
)

st.title("💳 Subscription & Billing")

if "user_id" not in st.session_state:
    st.error("Please log in first.")
    st.stop()

user_id = st.session_state.get("user_id")

st.markdown("## Professional Plan")

st.markdown("""
### Included Features

✅ Unlimited Claims

✅ EOB Processing

✅ Underpayment Detection

✅ Revenue Recovery

✅ Reporting Dashboard

✅ Multi‑Clinic Support
""")

st.markdown("---")

active_subscription = None

try:

    response = requests.get(
        f"{API_URL}/subscriptions/"
    )

    if response.status_code == 200:

        subscriptions = response.json()

        user_subscriptions = [
            s for s in subscriptions
            if s["user_id"] == user_id
        ]

        active_subscriptions = [
            s for s in user_subscriptions
            if s.get("status") == "active"
        ]

        active_subscriptions.sort(
            key=lambda x: x.get(
                "created_at",
                ""
            ),
            reverse=True
        )

        if active_subscriptions:
            active_subscription = (
                active_subscriptions[0]
            )

except Exception:
    pass

st.subheader("Subscription Status")

if active_subscription:

    st.success("✅ Active Subscription")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Current Plan",
            active_subscription.get(
                "plan_name",
                "Professional"
            )
        )

    with col2:
        st.metric(
            "Status",
            active_subscription.get(
                "status",
                "active"
            ).upper()
        )

    st.markdown("### Subscription Details")

    st.write(
        f"**Customer ID:** "
        f"{active_subscription.get('stripe_customer_id', 'N/A')}"
    )

    st.write(
        f"**Subscription ID:** "
        f"{active_subscription.get('stripe_subscription_id', 'N/A')}"
    )

    created_at = active_subscription.get(
        "created_at"
    )

    if created_at:

        st.write(
            f"**Activated:** {created_at}"
        )

    st.info(
        "Your subscription is active and all platform features are unlocked."
    )

else:

    st.warning(
        "No active subscription found."
    )

    st.info(
        "Subscribe below to unlock all Dental AI features."
    )

    if st.button(
        "🚀 Subscribe with Stripe",
        use_container_width=True
    ):

        try:

            response = requests.post(
                f"{API_URL}/billing/create-checkout-session",
                params={
                    "user_id": user_id
                }
            )

            if response.status_code == 200:

                checkout_url = (
                    response.json()
                    .get("checkout_url")
                )

                if checkout_url:

                    webbrowser.open(
                        checkout_url
                    )

                else:

                    st.error(
                        "Checkout URL not returned."
                    )

            else:

                st.error(
                    "Unable to create checkout session."
                )

        except Exception as e:

            st.error(
                f"Checkout Error: {str(e)}"
            )

st.markdown("---")

st.info(
    "🔒 Payments are securely processed by Stripe."
)