import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
import requests


st.set_page_config(
    page_title="Login",
    layout="centered"
)

st.title("🔐 Login")

username = st.text_input("Username")

password = st.text_input(
    "Password",
    type="password"
)

if st.button("Login"):

    try:

        response = requests.post(
            "http://localhost:8000/auth/login",
            params={
                "username": username,
                "password": password
            }
        )

        if response.status_code != 200:
            st.error(response.text)
            st.stop()

        result = response.json()

        st.session_state["logged_in"] = True
        st.session_state["username"] = username
        st.session_state["user_id"] = result.get("user_id")
        st.session_state["role"] = result.get("role")
        st.session_state["clinic_id"] = result.get("clinic_id")

        st.success(
            f"Logged in as {username}"
        )

        st.rerun()

    except Exception as e:
        st.error(
            f"Login failed: {e}"
        )
