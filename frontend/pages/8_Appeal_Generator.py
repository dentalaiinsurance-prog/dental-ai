import streamlit as st
from api import api_post

from frontend.utils.subscription_guard import (
    require_active_subscription
)

st.set_page_config(
    page_title="Appeal Generator"
)

st.title("📄 Appeal Generator")

# Require login
if "token" not in st.session_state:
    st.error("You must log in first.")
    st.stop()

# Active Subscription Required
subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

st.subheader("Claim JSON")
claim_json = st.text_area(
    "Paste Claim JSON here"
)

st.subheader("EOB JSON")
eob_json = st.text_area(
    "Paste EOB JSON here"
)

st.subheader("Rules JSON")
rules_json = st.text_area(
    "Paste Rules JSON here"
)

st.subheader("Underpayments JSON")
under_json = st.text_area(
    "Paste Underpayments JSON here"
)

if st.button("Generate Appeal Letter"):

    try:

        payload = {
            "claim": eval(claim_json),
            "eob": eval(eob_json),
            "rules": eval(rules_json),
            "underpayments": eval(under_json)
        }

        result = api_post(
            "/appeal/generate",
            payload
        )

        st.success(
            "Appeal letter generated!"
        )

        st.json(result)

    except Exception as e:

        st.error(
            f"Invalid JSON: {e}"
        )