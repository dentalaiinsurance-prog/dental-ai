import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

API_BASE = "http://localhost:8000/analytics"

st.set_page_config(
    page_title="Underpayment Dashboard",
    layout="wide"
)

st.title("💸 Underpayment Dashboard")
st.caption("Track underpayment patterns across payers.")

# Login Required
if "username" not in st.session_state:

    st.error("Please login first.")

    st.stop()

# Active Subscription Required
subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

st.markdown("---")


def load_underpayments():

    try:

        response = requests.get(
            f"{API_BASE}/underpayments",
            timeout=30
        )

        if response.status_code != 200:
            return {}

        return response.json().get(
            "summary",
            {}
        )

    except Exception:
        return {}


summary = load_underpayments()

if not summary:

    st.warning(
        "No underpayment data available."
    )

else:

    for payer, data in summary.items():

        st.subheader(
            f"🔹 {payer.upper()}"
        )

        st.metric(
            "Underpayment Count",
            data.get(
                "count",
                0
            )
        )

        st.metric(
            "Total Underpaid",
            f"${data.get('total_underpaid', 0)}"
        )

        st.markdown("---")