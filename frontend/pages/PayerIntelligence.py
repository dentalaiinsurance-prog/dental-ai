import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

ANALYTICS_API = "http://localhost:8000/analytics"

st.set_page_config(
    page_title="Payer Intelligence Dashboard",
    layout="wide"
)

st.title("🏦 Payer Intelligence Dashboard")

st.caption(
    "Deep analytics on payer denial behavior, underpayments, and revenue leakage."
)

# ------------------------------------------------------------
# ACCESS CONTROL
# ------------------------------------------------------------

if "username" not in st.session_state:

    st.error(
        "Please login first."
    )

    st.stop()

subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

st.markdown("---")

# ------------------------------------------------------------
# LOAD ANALYTICS
# ------------------------------------------------------------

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

# ------------------------------------------------------------
# LOAD DATA
# ------------------------------------------------------------

denials = load_denials()
underpayments = load_underpayments()

payers = sorted(
    set(
        list(denials.keys())
        + list(underpayments.keys())
    )
)

if not payers:

    st.info(
        "No payer analytics available."
    )

    st.stop()

# ------------------------------------------------------------
# SELECT PAYER
# ------------------------------------------------------------

selected_payer = st.selectbox(
    "Select Payer",
    payers
)

st.markdown("---")

# ------------------------------------------------------------
# PAYER SUMMARY
# ------------------------------------------------------------

st.subheader(
    f"📊 Summary for {selected_payer.upper()}"
)

payer_denials = sum(
    denials.get(
        selected_payer,
        {}
    ).values()
)

payer_underpay_count = (
    underpayments.get(
        selected_payer,
        {}
    ).get(
        "count",
        0
    )
)

payer_underpay_total = (
    underpayments.get(
        selected_payer,
        {}
    ).get(
        "total_underpaid",
        0
    )
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Denials",
    payer_denials
)

col2.metric(
    "Underpayments",
    payer_underpay_count
)

col3.metric(
    "Underpaid ($)",
    payer_underpay_total
)

st.markdown("---")

# ------------------------------------------------------------
# DENIAL REASONS
# ------------------------------------------------------------

st.subheader(
    "🚫 Denial Reasons"
)

payer_denial_reasons = denials.get(
    selected_payer,
    {}
)

if not payer_denial_reasons:

    st.info(
        "No denial reasons recorded for this payer."
    )

else:

    for reason, count in payer_denial_reasons.items():

        st.write(
            f"- **{reason}**: {count} occurrences"
        )

st.markdown("---")

# ------------------------------------------------------------
# UNDERPAYMENT DETAILS
# ------------------------------------------------------------

st.subheader(
    "💸 Underpayment Behavior"
)

payer_underpay_data = underpayments.get(
    selected_payer,
    {}
)

if payer_underpay_data.get(
    "count",
    0
) == 0:

    st.info(
        "No underpayment activity recorded for this payer."
    )

else:

    st.write(
        f"- Underpayment Count: "
        f"**{payer_underpay_data['count']}**"
    )

    st.write(
        f"- Total Underpaid: "
        f"**${payer_underpay_data['total_underpaid']}**"
    )

st.markdown("---")

# ------------------------------------------------------------
# INSIGHTS
# ------------------------------------------------------------

st.subheader(
    "🧠 Payer Insights"
)

insights = []

if payer_denials > 0:

    insights.append(
        f"{selected_payer.upper()} shows recurring denial patterns. "
        f"Review documentation and coding alignment."
    )

if payer_underpay_count > 0:

    insights.append(
        f"{selected_payer.upper()} has measurable underpayment behavior. "
        f"Consider automated appeal triggers."
    )

if payer_underpay_total > 0:

    insights.append(
        f"Revenue leakage detected: "
        f"${payer_underpay_total} underpaid. "
        f"Review fee schedules and payer contracts."
    )

if not insights:

    st.info(
        "No significant payer insights yet."
    )

else:

    for insight in insights:

        st.write(
            f"- {insight}"
        )

st.markdown("---")

st.info(
    "🔒 Payer Intelligence analytics require an active subscription."
)