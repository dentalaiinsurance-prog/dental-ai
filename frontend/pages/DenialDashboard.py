import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

API_BASE = "http://localhost:8000/analytics"

st.set_page_config(
    page_title="Denial Dashboard",
    layout="wide"
)

st.title("🚫 Denial Dashboard")

st.caption(
    "Analyze denial trends across payers."
)

# Login Required
if "username" not in st.session_state:

    st.error(
        "Please login first."
    )

    st.stop()

# Active Subscription Required
subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)


def load_denials():

    try:

        response = requests.get(
            f"{API_BASE}/denials"
        )

        return response.json().get(
            "summary",
            {}
        )

    except Exception:

        return {}


summary = load_denials()

if not summary:

    st.error(
        "No denial data available."
    )

else:

    for payer, reasons in summary.items():

        st.subheader(
            f"🔹 {payer.upper()}"
        )

        for reason, count in reasons.items():

            st.write(
                f"- {reason}: "
                f"**{count} occurrences**"
            )