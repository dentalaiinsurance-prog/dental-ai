import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

from frontend.config import API_URL

ANALYTICS_API = f"{API_URL}/analytics"
EVENT_API = f"{API_URL}/events"



if "username" not in st.session_state:
    st.error("Please login first.")
    st.stop()

require_active_subscription()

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
# PAGE UI
# ============================================================

st.title("💰 Revenue Recovery Dashboard")

st.caption(
    "Identify underpayments, appeal-ready claims, "
    "and recoverable revenue across payers."
)

clinic_id = st.text_input(
    "Clinic ID",
    "clinic_001"
)

st.markdown("---")

# ============================================================
# LOAD DATA
# ============================================================

denials = load_denials()
underpayments = load_underpayments()
events = load_events(clinic_id)

# ============================================================
# SUMMARY METRICS
# ============================================================

st.subheader("📊 Recovery Summary")

total_underpay_count = sum(
    data["count"]
    for data in underpayments.values()
)

total_underpaid_amount = sum(
    data["total_underpaid"]
    for data in underpayments.values()
)

appeal_ready_claims = [
    e for e in events
    if "appeal" in e["step"].lower()
    or "denial" in e["step"].lower()
]

col1, col2, col3 = st.columns(3)

col1.metric(
    "Underpayment Cases",
    total_underpay_count
)

col2.metric(
    "Recoverable Revenue ($)",
    total_underpaid_amount
)

col3.metric(
    "Appeal-Ready Claims",
    len(appeal_ready_claims)
)

st.markdown("---")

# ============================================================
# PAYER RECOVERY BREAKDOWN
# ============================================================

st.subheader("🏦 Payer Recovery Breakdown")

if not underpayments:

    st.info(
        "No underpayment analytics available."
    )

else:

    for payer, data in underpayments.items():

        st.markdown(
            f"### 🔹 {payer.upper()}"
        )

        st.write(
            f"- Underpayment Count: "
            f"**{data['count']}**"
        )

        st.write(
            f"- Recoverable Revenue: "
            f"**${data['total_underpaid']}**"
        )

        if data["count"] > 0:

            st.success(
                f"Recovery Opportunity: "
                f"${data['total_underpaid']}"
            )

        st.markdown("---")

# ============================================================
# APPEAL READY CLAIMS
# ============================================================

st.subheader("📨 Appeal-Ready Claims")

if not appeal_ready_claims:

    st.info(
        "No appeal-ready claims detected."
    )

else:

    for event in appeal_ready_claims:

        with st.expander(
            f"{event['step']} — "
            f"Claim {event['claim_id']}"
        ):
            st.json(
                event["result"]
            )

st.markdown("---")

# ============================================================
# RECOVERY INSIGHTS
# ============================================================

st.subheader("🧠 Recovery Insights")

insights = []

if total_underpaid_amount > 0:

    insights.append(
        f"Total recoverable revenue is "
        f"**${total_underpaid_amount}** "
        f"— prioritize high-value claims."
    )

if total_underpay_count > 10:

    insights.append(
        "High underpayment volume detected — "
        "consider automated appeals for "
        "recurring payers."
    )

if len(appeal_ready_claims) > 0:

    insights.append(
        "Appeal-ready claims identified — "
        "immediate recovery action recommended."
    )

if not insights:

    st.info(
        "No significant recovery insights yet."
    )

else:

    for insight in insights:

        st.write(
            f"- {insight}"
        )

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================