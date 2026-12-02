import streamlit as st
import requests

# 1️⃣ Require login
token = st.session_state.get("access_token")
role = st.session_state.get("role")

if not token:
    st.warning("Please log in first (go to Auth page).")
    st.stop()

# 2️⃣ Only DSO owners allowed
if role != "dso_owner":
    st.error("Only DSO owners can access the Omniverse dashboard.")
    st.stop()

# ---- PAGE CONTENT ----
st.title("🌐 DSO Omniverse Control Tower")

st.write("Global automation, multi-clinic intelligence, and DSO-wide analytics go here.")
