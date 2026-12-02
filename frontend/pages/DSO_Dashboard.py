import streamlit as st
import requests
from pages.SessionGuard import require_login, require_roles

BASE_URL = "http://localhost:8000"

def run():
    token, role = require_login()
    require_roles(["dso_owner"])

    st.title("🏢 DSO Dashboard")

    resp_me = requests.get(f"{BASE_URL}/auth/me", params={"token": token})
    me = resp_me.json()
    dso_id = me.get("dso_id")

    if not dso_id:
        st.error("You are not assigned to a DSO.")
        st.stop()

    st.success(f"DSO ID: {dso_id}")
    st.markdown("---")

    st.subheader("📊 Clinics Overview")

    resp_clinics = requests.get(f"{BASE_URL}/claims/list", params={"token": token})
    if resp_clinics.status_code != 200:
        st.error("Unable to load clinics")
        st.stop()

    st.info("This dashboard will expand as more DSO features are added.")
