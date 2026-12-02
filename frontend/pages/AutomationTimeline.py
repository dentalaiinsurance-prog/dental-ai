import streamlit as st
import requests
from datetime import datetime

EVENT_API = "http://localhost:8000/events"
AUTOMATION_API = "http://localhost:8000/automation"


# ============================================================
# LOAD EVENTS
# ============================================================

def load_events(clinic_id: str):
    try:
        response = requests.get(f"{EVENT_API}/{clinic_id}")
        return response.json().get("events", [])
    except Exception:
        return []


# ============================================================
# RUN AUTOMATION (OPTIONAL)
# ============================================================

def run_automation(clinic_id: str, claim_id: str):
    try:
        response = requests.post(f"{AUTOMATION_API}/run/{clinic_id}/{claim_id}")
        return response.json().get("automation", {})
    except Exception:
        return {}


# ============================================================
# PAGE UI
# ============================================================

st.title("🕒 Automation Timeline")
st.caption("Chronological view of all automation events for a clinic.")

clinic_id = st.text_input("Clinic ID", "clinic_001")

st.markdown("---")

# ============================================================
# OPTIONAL: RUN AUTOMATION
# ============================================================

st.subheader("⚙️ Run Automation for a Claim")

claim_id = st.text_input("Claim ID", "CLAIM-12345")

if st.button("Run Automation"):
    result = run_automation(clinic_id, claim_id)
    if result:
        st.success("Automation completed — events added to timeline")
    else:
        st.error("Automation failed or API unavailable")

st.markdown("---")

# ============================================================
# TIMELINE VIEW
# ============================================================

st.subheader("📜 Automation Event Timeline")

events = load_events(clinic_id)

if not events:
    st.info("No events yet.")
else:
    # Reverse chronological order (newest first)
    events = list(reversed(events))

    for event in events:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with st.container():
            st.markdown(f"### 🟦 {event['step']}")
            st.write(f"**Claim:** {event['claim_id']}")
            st.write(f"**Time:** {timestamp}")

            st.write("**Details:**")
            st.json(event["result"])

            st.markdown("---")

# ============================================================
# CLEAR EVENTS
# ============================================================

if st.button("Clear Timeline"):
    try:
        requests.post(f"{EVENT_API}/{clinic_id}/clear")
        st.success("Timeline cleared")
    except Exception:
        st.error("Failed to clear timeline")
