import streamlit as st
import requests

AUTH_BASE = "http://localhost:8000/auth"

st.title("🔐 Account Access")

mode = st.radio("Choose action", ["Register DSO Owner", "Verify Email", "Login"])

if mode == "Register DSO Owner":
    st.subheader("Register as DSO Owner")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    dso_name = st.text_input("DSO Name")

    if st.button("Register"):
        try:
            payload = {
                "email": email,
                "password": password,
                "dso_name": dso_name,
            }
            resp = requests.post(f"{AUTH_BASE}/register", json=payload)
            data = resp.json()
            if resp.status_code == 200:
                st.success(data.get("message", "Registered. Check email for verification code."))
            else:
                st.error(data.get("detail", "Registration failed."))
        except Exception:
            st.error("Unable to reach auth server.")

elif mode == "Verify Email":
    st.subheader("Verify Email")

    email = st.text_input("Email")
    code = st.text_input("Verification Code")

    if st.button("Verify"):
        try:
            payload = {
                "email": email,
                "code": code,
            }
            resp = requests.post(f"{AUTH_BASE}/verify-email", json=payload)
            data = resp.json()
            if resp.status_code == 200:
                st.success(data.get("message", "Email verified."))
            else:
                st.error(data.get("detail", "Verification failed."))
        except Exception:
            st.error("Unable to reach auth server.")

elif mode == "Login":
    st.subheader("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        try:
            data = {
                "username": email,
                "password": password,
            }
            resp = requests.post(f"{AUTH_BASE}/login", data=data)
            result = resp.json()

            if resp.status_code == 200:
                st.success("Logged in successfully.")
                st.session_state["access_token"] = result["access_token"]
                st.session_state["role"] = result["role"]
            else:
                st.error(result.get("detail", "Login failed."))
        except Exception:
            st.error("Unable to reach auth server.")
