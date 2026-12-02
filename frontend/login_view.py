import streamlit as st
import requests

API_LOGIN = "http://localhost:8000/auth/login"


def show_login_view():
    st.title("Dental AI Login")

    if (
        "logged_in" in st.session_state
        and st.session_state["logged_in"]
    ):
        st.success(
            f"Logged in as {st.session_state['username']}"
        )
        return

    st.markdown(
        "### Please sign in to continue"
    )

    username = st.text_input(
        "Username"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        if not username or not password:
            st.error(
                "Please enter both username and password."
            )
            return

        try:

            resp = requests.post(
                API_LOGIN,
                params={
                    "username": username,
                    "password": password
                }
            )

            if resp.status_code != 200:
                st.error(
                    f"Login failed: {resp.text}"
                )
                return

            data = resp.json()

            st.session_state["logged_in"] = True
            st.session_state["username"] = username
            st.session_state["role"] = data.get(
                "role",
                "doctor"
            )
            st.session_state["clinic_id"] = data.get(
                "clinic_id"
            )
            st.session_state["user_id"] = data.get(
                "user_id"
            )

            st.success(
                f"Logged in as {username}"
            )

            st.rerun()

        except Exception as e:
            st.error(
                f"Login failed: {e}"
            )
