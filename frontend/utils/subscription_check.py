import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"


def has_active_subscription():

    user_id = st.session_state.get("user_id")

    if not user_id:
        return False

    try:

        response = requests.get(
            f"{API_URL}/subscriptions/"
        )

        if response.status_code != 200:
            return False

        subscriptions = response.json()

        active_subscription = next(
            (
                s
                for s in subscriptions
                if s["user_id"] == user_id
                and s["status"] == "active"
            ),
            None,
        )

        return active_subscription is not None

    except Exception:
        return False