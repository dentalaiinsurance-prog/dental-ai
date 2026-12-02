import streamlit as st
import requests

API_BASE = "http://localhost:8000/webhooks"

# ============================================================
# API CALLS
# ============================================================

def add_webhook(clinic_id: str, url: str):
    try:
        response = requests.post(f"{API_BASE}/{clinic_id}/add", json={"url": url})
        return response.json()
    except Exception:
        return {"status": "error", "message": "API unavailable"}


def list_webhooks(clinic_id: str):
    try:
        response = requests.get(f"{API_BASE}/{clinic_id}")
        return response.json().get("webhooks", [])
    except Exception:
        return []


def clear_webhooks(clinic_id: str):
    try:
        response = requests.post(f"{API_BASE}/{clinic_id}/clear")
        return response.json()
    except Exception:
        return {"status": "error", "message": "API unavailable"}


def push_events(clinic_id: str):
    try:
        response = requests.post(f"{API_BASE}/{clinic_id}/push")
        return response.json()
    except Exception:
        return {"status": "error", "message": "API unavailable"}


# ============================================================
# PAGE UI
# ============================================================

st.title("🔗 Integration Settings")
st.caption("Manage external webhook integrations for automation alerts.")

clinic_id = st.text_input("Clinic ID", "clinic_001")

st.markdown("---")

# ============================================================
# ADD WEBHOOK
# ============================================================

st.subheader("➕ Add Webhook Integration")

new_url = st.text_input("Webhook URL")

if st.button("Add Webhook"):
    if not new_url:
        st.error("Please enter a webhook URL.")
    else:
        result = add_webhook(clinic_id, new_url)
        if result.get("status") == "success":
            st.success("Webhook added")
        else:
            st.error(result.get("message", "Error adding webhook"))

st.markdown("---")

# ============================================================
# LIST WEBHOOKS
# ============================================================

st.subheader("📋 Connected Webhooks")

webhooks = list_webhooks(clinic_id)

if not webhooks:
    st.info("No webhooks connected.")
else:
    for url in webhooks:
        st.write(f"- {url}")

st.markdown("---")

# ============================================================
# PUSH EVENTS
# ============================================================

st.subheader("🚀 Push Events to Webhooks")

if st.button("Send All Pending Events"):
    result = push_events(clinic_id)
    if result.get("status") == "success":
        st.success("Events pushed to all webhooks")
    else:
        st.error(result.get("message", "Error pushing events"))

st.markdown("---")

# ============================================================
# CLEAR WEBHOOKS
# ============================================================

st.subheader("🗑️ Clear All Webhooks")

if st.button("Clear Webhooks"):
    result = clear_webhooks(clinic_id)
    if result.get("status") == "success":
        st.success("All webhooks cleared")
    else:
        st.error(result.get("message", "Error clearing webhooks"))
