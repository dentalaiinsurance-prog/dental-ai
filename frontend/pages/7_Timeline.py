import streamlit as st
from api import api_get

from frontend.utils.subscription_guard import (
    require_active_subscription
)

st.set_page_config(
    page_title="Claim Timeline"
)

st.title("🕒 Claim Timeline")

if "username" not in st.session_state:

    st.error(
        "Please login first."
    )

    st.stop()

subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

procedure_code = st.text_input(
    "Procedure Code"
)

if st.button(
    "Load Timeline"
):

    timeline = api_get(
        f"/timeline/{procedure_code}"
    )

    if timeline:

        st.json(
            timeline
        )

    else:

        st.warning(
            "No timeline found for this procedure code."
        )