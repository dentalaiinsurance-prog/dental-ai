import streamlit as st
import requests
from datetime import datetime

# API endpoints
SUMMARY_API = "http://localhost:8000/claims/summary"
SEARCH_API = "http://localhost:8000/claims/search"
METADATA_API = "http://localhost:8000/claim-metadata"
ATTACH_API = "http://localhost:8000/claim-attachments"


# ============================================================
# API HELPERS
# ============================================================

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

st.title("🧩 Unified Claim Workspace")
st.caption("Everything about a claim — metadata, attachments, automation, denials, underpayments, documentation, recovery.")

clinic_id = st.text_input("Clinic ID", "clinic_001")
claim_id = st.text_input("Claim ID", "CLAIM-12345")

st.markdown("---")

if not claim_id:
    st.info("Enter a claim ID to open the workspace.")
    st.stop()

# ============================================================
# LOAD ALL DATA
# ============================================================

summary = get_claim_summary(clinic_id, claim_id)
events = get_claim_events(clinic_id, claim_id)
metadata = get_metadata(clinic_id, claim_id)
attachments = list_attachments(clinic_id, claim_id)

if summary.get("status") != "success":
    st.error("Claim not found.")
    st.stop()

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
                file_data = download_attachment(clinic_id, claim_id, filename)
                if file_data.get("status") == "success":
                    st.code(file_data["content"])
                else:
                    st.error("Download failed.")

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
        with st.expander(event["step"]):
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
        with st.expander(event["step"]):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# DOCUMENTATION ISSUES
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
        with st.expander(event["step"]):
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
        with st.expander(event["step"]):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# REVENUE RECOVERY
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
