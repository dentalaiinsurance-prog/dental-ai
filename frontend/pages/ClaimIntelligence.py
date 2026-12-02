import streamlit as st
import requests
from datetime import datetime

from frontend.utils.subscription_guard import (
    require_active_subscription
)

EVENT_API = "http://localhost:8000/events"
ANALYTICS_API = "http://localhost:8000/analytics"

# ============================================================
# ACCESS CONTROL
# ============================================================

st.set_page_config(
    page_title="Clinic Intelligence Dashboard",
    layout="wide"
)

st.title("🏥 Clinic Intelligence Dashboard")

st.caption(
    "High-level automation, denial, underpayment, and payer intelligence for the entire clinic."
)

if "username" not in st.session_state:

    st.error(
        "Please login first."
    )

    st.stop()

subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

clinic_id = st.text_input(
    "Clinic ID",
    "clinic_001"
)

st.markdown("---")

# ============================================================
# LOAD EVENTS
# ============================================================

def load_events(clinic_id: str):
    try:
        response = requests.get(
            f"{EVENT_API}/{clinic_id}"
        )
        return response.json().get(
            "events",
            []
        )
    except Exception:
        return []

# ============================================================
# LOAD ANALYTICS
# ============================================================

def load_denials():
    try:
        response = requests.get(
            f"{ANALYTICS_API}/denials"
        )
        return response.json().get(
            "summary",
            {}
        )
    except Exception:
        return {}


def load_underpayments():
    try:
        response = requests.get(
            f"{ANALYTICS_API}/underpayments"
        )
        return response.json().get(
            "summary",
            {}
        )
    except Exception:
        return {}

# ============================================================
# LOAD DATA
# ============================================================

events = load_events(clinic_id)
denials = load_denials()
underpayments = load_underpayments()

# ============================================================
# SUMMARY METRICS
# ============================================================

st.subheader("📊 Summary Metrics")

total_events = len(events)

total_denials = sum(
    sum(reasons.values())
    for reasons in denials.values()
)

total_underpayments = sum(
    data["count"]
    for data in underpayments.values()
)

total_underpaid_amount = sum(
    data["total_underpaid"]
    for data in underpayments.values()
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Automation Events",
    total_events
)

col2.metric(
    "Denials",
    total_denials
)

col3.metric(
    "Underpayments",
    total_underpayments
)

col4.metric(
    "Total Underpaid ($)",
    total_underpaid_amount
)

st.markdown("---")

# ============================================================
# PAYER PERFORMANCE
# ============================================================

st.subheader("🏦 Payer Performance Overview")

if not denials and not underpayments:

    st.info(
        "No payer analytics available."
    )

else:

    payers = set(
        list(denials.keys())
        + list(underpayments.keys())
    )

    for payer in payers:

        st.markdown(
            f"### 🔹 {payer.upper()}"
        )

        denial_count = sum(
            denials.get(
                payer,
                {}
            ).values()
        )

        underpay_count = underpayments.get(
            payer,
            {}
        ).get(
            "count",
            0
        )

        underpay_total = underpayments.get(
            payer,
            {}
        ).get(
            "total_underpaid",
            0
        )

        st.write(
            f"- Denials: **{denial_count}**"
        )

        st.write(
            f"- Underpayments: **{underpay_count}**"
        )

        st.write(
            f"- Underpaid Amount: **${underpay_total}**"
        )

        st.markdown("---")

# ============================================================
# AUTOMATION TIMELINE
# ============================================================

st.subheader("🕒 Automation Activity Timeline")

if not events:

    st.info(
        "No automation events yet."
    )

else:

    events = list(
        reversed(events)
    )

    for event in events:

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        with st.expander(
            f"{event['step']} — Claim {event['claim_id']}"
        ):

            st.write(
                f"**Time:** {timestamp}"
            )

            st.json(
                event["result"]
            )

st.markdown("---")

# ============================================================
# CLEAR INTELLIGENCE
# ============================================================

if st.button(
    "Clear Clinic Intelligence"
):

    try:

        requests.post(
            f"{EVENT_API}/{clinic_id}/clear"
        )

        st.success(
            "Clinic intelligence cleared"
        )

    except Exception:

        st.error(
            "Failed to clear intelligence"
        )

st.markdown("---")

st.info(
    "🔒 This dashboard requires an active subscription."
)