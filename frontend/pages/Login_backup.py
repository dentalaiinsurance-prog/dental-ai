import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

def run():
    st.title("🔐 Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        resp = requests.post(
            f"{BASE_URL}/auth/login",
            json={"email": email, "password": password}
        )

        if resp.status_code == 200:
            data = resp.json()
            st.session_state["token"] = data["token"]
            st.session_state["role"] = data["role"]
            st.session_state["clinic_id"] = data["clinic_id"]
            st.session_state["dso_id"] = data["dso_id"]
            st.success("Logged in.")
        else:
            st.error(resp.json().get("detail", "Login failed"))
