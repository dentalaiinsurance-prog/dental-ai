import streamlit as st
from api import api_post

from frontend.utils.subscription_guard import (
    require_active_subscription
)

st.set_page_config(
    page_title="Underpayment Detector"
)

st.title("💸 Underpayment Detector")

# Require login
if "token" not in st.session_state:
    st.error(
        "You must log in first."
    )
    st.stop()

require_active_subscription()

st.subheader("EOB JSON")

eob_json = st.text_area(
    "Paste EOB JSON here"
)

st.subheader("Claim JSON")

claim_json = st.text_area(
    "Paste Claim JSON here"
)

if st.button(
    "Check Underpayment"
):

    try:

        payload = {
            "eob": eval(eob_json),
            "claim": eval(claim_json)
        }

        result = api_post(
            "/underpayment/check",
            payload
        )

        st.json(result)

    except Exception as e:

        st.error(
            f"Invalid JSON: {e}"
        )