import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"


def require_active_subscription():

    user_id = st.session_state.get("user_id")

    if not user_id:

        st.error("Please log in first.")
        st.stop()

    try:

        response = requests.get(
            f"{API_URL}/subscriptions/",
            timeout=10
        )

        if response.status_code != 200:

            st.error(
                "Unable to verify subscription status."
            )

            st.stop()

        subscriptions = response.json()

        active_subscription = next(
            (
                sub
                for sub in subscriptions
                if sub.get("user_id") == user_id
                and sub.get("status") == "active"
            ),
            None
        )

        if active_subscription is None:

            st.error(
                "🔒 An active subscription is required."
            )

            st.info(
                "Please visit the Billing page to activate your subscription."
            )

            st.stop()

        return active_subscription

    except requests.exceptions.RequestException:

        st.error(
            "Unable to connect to subscription services."
        )

        st.stop()

    except Exception:

        st.error(
            "An unexpected error occurred while checking your subscription."
        )

        st.stop()