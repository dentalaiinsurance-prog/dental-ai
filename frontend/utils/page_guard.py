import streamlit as st

from frontend.utils.subscription_guard import (
    require_active_subscription
)

def protect_page():

    if "username" not in st.session_state:

        st.error(
            "Please login first."
        )

        st.stop()

    return require_active_subscription()