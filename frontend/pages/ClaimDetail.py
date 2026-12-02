import streamlit as st
import requests
from datetime import datetime

EVENT_API = "http://localhost:8000/events"
SUMMARY_API = "http://localhost:8000/claims/summary"
SEARCH_API = "http://localhost:8000/claims/search"


# ============================================================
# LOAD CLAIM SUMMARY
# ============================================================

def get_claim_summary(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{SUMMARY_API}/{clinic_id}/{claim_id}")
        return response.json()
    except Exception:
        return {"status": "error"}


# ============================================================
# LOAD CLAIM EVENTS
# ============================================================

def load_claim_events(clinic_id: str, claim_id: str):
    try:
        response = requests.get(
            f"{SEARCH_API}/{clinic_id}",
            params={"claim_id": claim_id}
        )
        return response.json().get("results", [])
    except Exception:
        return []


# ============================================================
# PAGE UI
# ============================================================

st.title("📁 Claim Detail")
st.caption("Full intelligence view for a single claim.")

clinic_id = st.text_input("Clinic ID", "clinic_001")
claim_id = st.text_input("Claim ID", "CLAIM-12345")

st.markdown("---")

if not claim_id:
    st.info("Enter a claim ID to view details.")
    st.stop()

# ============================================================
# LOAD DATA
# ============================================================

summary = get_claim_summary(clinic_id, claim_id)
events = load_claim_events(clinic_id, claim_id)

if summary.get("status") != "success":
    st.error("Claim not found or no data available.")
    st.stop()

# ============================================================
# CLAIM SUMMARY PANEL
# ============================================================

st.subheader("📊 Claim Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Denials", summary["denials"])
col2.metric("Underpayments", summary["underpayments"])
col3.metric("Doc Issues", summary["documentation_issues"])
col4.metric("Appeal Ready", summary["appeal_ready"])

st.markdown("---")

# ============================================================
# CLAIM METADATA (Basic)
# ============================================================

st.subheader("📄 Claim Metadata")

st.write(f"**Claim ID:** {claim_id}")
st.write(f"**Clinic ID:** {clinic_id}")
st.write(f"**Total Events:** {len(events)}")

st.markdown("---")

# ============================================================
# AUTOMATION TIMELINE
# ============================================================

st.subheader("🕒 Automation Timeline")

if not events:
    st.info("No automation events for this claim.")
else:
    for event in events:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with st.expander(f"{event['step']} — {timestamp}"):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# DENIAL ANALYSIS
# ============================================================

st.subheader("🚫 Denial Analysis")

denial_events = [e for e in events if "denial" in e["step"].lower()]

if not denial_events:
    st.info("No denial activity detected.")
else:
    for event in denial_events:
        with st.expander(f"Denial Event — {event['step']}"):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# UNDERPAYMENT ANALYSIS
# ============================================================

st.subheader("💸 Underpayment Analysis")

underpay_events = [e for e in events if "underpayment" in e["step"].lower()]

if not underpay_events:
    st.info("No underpayment activity detected.")
else:
    for event in underpay_events:
        with st.expander(f"Underpayment Event — {event['step']}"):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# DOCUMENTATION ANALYSIS
# ============================================================

st.subheader("📂 Documentation Issues")

doc_events = [
    e for e in events
    if "documentation" in e["step"].lower()
    or "missing" in e["step"].lower()
    or "required" in e["step"].lower()
]

if not doc_events:
    st.info("No documentation issues detected.")
else:
    for event in doc_events:
        with st.expander(f"Documentation Issue — {event['step']}"):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# APPEAL READINESS
# ============================================================

st.subheader("📨 Appeal Readiness")

appeal_events = [
    e for e in events
    if "appeal" in e["step"].lower() or "denial" in e["step"].lower()
]

if not appeal_events:
    st.info("No appeal-ready signals detected.")
else:
    for event in appeal_events:
        with st.expander(f"Appeal Event — {event['step']}"):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# REVENUE RECOVERY POTENTIAL
# ============================================================

st.subheader("💰 Revenue Recovery Potential")

if summary["underpayments"] == 0:
    st.info("No recoverable revenue detected.")
else:
    st.success("Recoverable revenue detected — review underpayment events above.")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
