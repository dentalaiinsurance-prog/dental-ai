import streamlit as st
import requests
from datetime import datetime

# API endpoints
EVENT_API = "http://localhost:8000/events"
SUMMARY_API = "http://localhost:8000/claims/summary"
SEARCH_API = "http://localhost:8000/claims/search"
METADATA_API = "http://localhost:8000/claim-metadata"
ATTACH_API = "http://localhost:8000/claim-attachments"


# ============================================================
# API HELPERS
# ============================================================

def get_all_events(clinic_id: str):
    try:
        response = requests.get(f"{EVENT_API}/{clinic_id}")
        return response.json().get("events", [])
    except Exception:
        return []


def get_claim_summary(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{SUMMARY_API}/{clinic_id}/{claim_id}")
        return response.json()
    except Exception:
        return {"status": "error"}


def get_claim_events(clinic_id: str, claim_id: str):
    try:
        response = requests.get(
            f"{SEARCH_API}/{clinic_id}",
            params={"claim_id": claim_id}
        )
        return response.json().get("results", [])
    except Exception:
        return []


def get_metadata(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{METADATA_API}/{clinic_id}/{claim_id}")
        return response.json()
    except Exception:
        return {"status": "error"}


def list_attachments(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{ATTACH_API}/{clinic_id}/{claim_id}")
        return response.json().get("attachments", [])
    except Exception:
        return []


def download_attachment(clinic_id: str, claim_id: str, filename: str):
    try:
        response = requests.get(f"{ATTACH_API}/{clinic_id}/{claim_id}/download/{filename}")
        return response.json()
    except Exception:
        return {"status": "error"}


# ============================================================
# PAGE UI
# ============================================================

st.title("🏥 Unified Clinic Workspace")
st.caption("Everything for the entire clinic — claims, automation, denials, underpayments, documentation, recovery, attachments.")

clinic_id = st.text_input("Clinic ID", "clinic_001")

st.markdown("---")

# ============================================================
# LOAD ALL EVENTS FOR CLINIC
# ============================================================

events = get_all_events(clinic_id)

if not events:
    st.info("No events found for this clinic.")
    st.stop()

# Build claim list
claims = sorted(set([e["claim_id"] for e in events]))

# ============================================================
# CLAIM SELECTOR
# ============================================================

st.subheader("📋 Claims in Clinic")

selected_claim = st.selectbox("Select Claim", claims)

st.markdown("---")

# ============================================================
# LOAD CLAIM DATA
# ============================================================

summary = get_claim_summary(clinic_id, selected_claim)
claim_events = get_claim_events(clinic_id, selected_claim)
metadata = get_metadata(clinic_id, selected_claim)
attachments = list_attachments(clinic_id, selected_claim)

# ============================================================
# CLAIM SUMMARY PANEL
# ============================================================

st.subheader("📊 Claim Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Denials", summary.get("denials", 0))
col2.metric("Underpayments", summary.get("underpayments", 0))
col3.metric("Doc Issues", summary.get("documentation_issues", 0))
col4.metric("Appeal Ready", summary.get("appeal_ready", 0))

st.markdown("---")

# ============================================================
# METADATA PANEL
# ============================================================

st.subheader("📄 Claim Metadata")

if metadata.get("status") == "success":
    st.json(metadata["metadata"])
else:
    st.info("No metadata found for this claim.")

st.markdown("---")

# ============================================================
# ATTACHMENTS PANEL
# ============================================================

st.subheader("📎 Attachments")

if not attachments:
    st.info("No attachments uploaded.")
else:
    for filename in attachments:
        with st.expander(filename):
            st.write(f"**Filename:** {filename}")
            if st.button(f"Download {filename}"):
                file_data = download_attachment(clinic_id, selected_claim, filename)
                if file_data.get("status") == "success":
                    st.code(file_data["content"])
                else:
                    st.error("Download failed.")

st.markdown("---")

# ============================================================
# AUTOMATION TIMELINE
# ============================================================

st.subheader("🕒 Automation Timeline")

if not claim_events:
    st.info("No automation events for this claim.")
else:
    for event in claim_events:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with st.expander(f"{event['step']} — {timestamp}"):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# DENIAL ANALYSIS
# ============================================================

st.subheader("🚫 Denial Analysis")

denial_events = [e for e in claim_events if "denial" in e["step"].lower()]

if not denial_events:
    st.info("No denial activity detected.")
else:
    for event in denial_events:
        with st.expander(event["step"]):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# UNDERPAYMENT ANALYSIS
# ============================================================

st.subheader("💸 Underpayment Analysis")

underpay_events = [e for e in claim_events if "underpayment" in e["step"].lower()]

if not underpay_events:
    st.info("No underpayment activity detected.")
else:
    for event in underpay_events:
        with st.expander(event["step"]):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# DOCUMENTATION ISSUES
# ============================================================

st.subheader("📂 Documentation Issues")

doc_events = [
    e for e in claim_events
    if "documentation" in e["step"].lower()
    or "missing" in e["step"].lower()
    or "required" in e["step"].lower()
]

if not doc_events:
    st.info("No documentation issues detected.")
else:
    for event in doc_events:
        with st.expander(event["step"]):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# APPEAL READINESS
# ============================================================

st.subheader("📨 Appeal Readiness")

appeal_events = [
    e for e in claim_events
    if "appeal" in e["step"].lower() or "denial" in e["step"].lower()
]

if not appeal_events:
    st.info("No appeal-ready signals detected.")
else:
    for event in appeal_events:
        with st.expander(event["step"]):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# REVENUE RECOVERY
# ============================================================

st.subheader("💰 Revenue Recovery Potential")

if summary.get("underpayments", 0) == 0:
    st.info("No recoverable revenue detected.")
else:
    st.success("Recoverable revenue detected — review underpayment events above.")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
