import streamlit as st
from api import api_post

from frontend.utils.subscription_guard import (
    require_active_subscription
)

st.set_page_config(
    page_title="Denial Prediction"
)

st.title("⚠️ Denial Prediction Dashboard")

# Require login
if "token" not in st.session_state:
    st.error(
        "You must log in first."
    )
    st.stop()

require_active_subscription()

st.subheader("Claim JSON")

claim_json = st.text_area(
    "Paste Claim JSON here"
)

st.subheader("Rules JSON")

rules_json = st.text_area(
    "Paste Rules JSON here"
)

st.subheader("Underpayments JSON")

under_json = st.text_area(
    "Paste Underpayments JSON here"
)

if st.button(
    "Predict Denial"
):

    try:

        payload = {
            "claim": eval(claim_json),
            "rules": eval(rules_json),
            "underpayments": eval(under_json)
        }

        result = api_post(
            "/denial/predict",
            payload
        )

        st.json(result)

    except Exception as e:

        st.error(
            f"Invalid JSON: {e}"
        )