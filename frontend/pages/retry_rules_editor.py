import streamlit as st
import requests

BACKEND_URL = "http://backend:8000"

st.title("Retry Rules Editor")

try:
    r = requests.get(f"{BACKEND_URL}/retry/rules")
    data = r.json()

    if data.get("status") != "ok":
        st.error("Failed to load retry rules")
        rules = {}
    else:
        rules = data.get("rules", {})

except Exception as e:
    st.error(f"Error loading rules: {e}")
    rules = {}

auto_retry_enabled = st.checkbox(
    "Enable Auto Retry",
    value=rules.get("auto_retry_enabled", True)
)

max_retries = st.number_input(
    "Max Retries",
    min_value=0,
    max_value=10,
    value=rules.get("max_retries", 3)
)

retry_delay_seconds = st.number_input(
    "Retry Delay (seconds)",
    min_value=1,
    max_value=3600,
    value=rules.get("retry_delay_seconds", 30)
)

if st.button("Save Rules"):
    new_rules = {
        "auto_retry_enabled": auto_retry_enabled,
        "max_retries": max_retries,
        "retry_delay_seconds": retry_delay_seconds
    }

    try:
        r = requests.post(f"{BACKEND_URL}/retry/rules/save", json=new_rules)
        data = r.json()

        if data.get("status") == "ok":
            st.success("Retry rules saved")
        else:
            st.error(data.get("message", "Failed to save rules"))

    except Exception as e:
        st.error(f"Error: {e}")
