import streamlit as st
import requests
from datetime import datetime

# API endpoints
EVENT_API = "http://localhost:8000/events"
SUMMARY_API = "http://localhost:8000/claims/summary"
METADATA_API = "http://localhost:8000/claim-metadata"
ATTACH_API = "http://localhost:8000/claim-attachments"
ANALYTICS_API = "http://localhost:8000/analytics"


# ============================================================
# API HELPERS
# ============================================================

def get_clinic_events(clinic_id: str):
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


def load_denials():
    try:
        response = requests.get(f"{ANALYTICS_API}/denials")
        return response.json().get("summary", {})
    except Exception:
        return {}


def load_underpayments():
    try:
        response = requests.get(f"{ANALYTICS_API}/underpayments")
        return response.json().get("summary", {})
    except Exception:
        return {}


# ============================================================
# PAGE UI
# ============================================================

st.title("🏢 Unified DSO Workspace")
st.caption("All clinics. All claims. All automation. All intelligence. One screen.")

clinic_list_text = st.text_area(
    "Enter clinic IDs (one per line)",
    "clinic_001\nclinic_002\nclinic_003"
)

clinic_ids = [c.strip() for c in clinic_list_text.split("\n") if c.strip()]

st.markdown("---")

# ============================================================
# LOAD GLOBAL ANALYTICS
# ============================================================

denials = load_denials()
underpayments = load_underpayments()

# ============================================================
# DSO SUMMARY PANEL
# ============================================================

st.subheader("📊 DSO-Level KPIs")

total_events = 0
total_denials = sum(sum(reasons.values()) for reasons in denials.values())
total_underpay_count = sum(data["count"] for data in underpayments.values())
total_underpaid_amount = sum(data["total_underpaid"] for data in underpayments.values())

for clinic_id in clinic_ids:
    total_events += len(get_clinic_events(clinic_id))

col1, col2, col3, col4 = st.columns(4)
col1.metric("Automation Events", total_events)
col2.metric("Total Denials", total_denials)
col3.metric("Underpayments", total_underpay_count)
col4.metric("Underpaid ($)", total_underpaid_amount)

st.markdown("---")

# ============================================================
# CLINIC COMPARISON TABLE
# ============================================================

st.subheader("🏥 Clinic Comparison")

comparison_rows = []

for clinic_id in clinic_ids:
    events = get_clinic_events(clinic_id)

    clinic_denials = total_denials
    clinic_underpay_count = total_underpay_count
    clinic_underpay_total = total_underpaid_amount

    comparison_rows.append({
        "Clinic": clinic_id,
        "Automation Events": len(events),
        "Denials": clinic_denials,
        "Underpayments": clinic_underpay_count,
        "Underpaid ($)": clinic_underpay_total
    })

st.dataframe(comparison_rows)

st.markdown("---")

# ============================================================
# CLINIC DETAIL VIEWER
# ============================================================

st.subheader("🔍 Clinic Detail Viewer")

selected_clinic = st.selectbox("Select Clinic", clinic_ids)

clinic_events = get_clinic_events(selected_clinic)
clinic_claims = sorted(set([e["claim_id"] for e in clinic_events]))

st.write(f"**Claims in {selected_clinic}:** {len(clinic_claims)}")

selected_claim = st.selectbox("Select Claim", clinic_claims)

st.markdown("---")

# ============================================================
# LOAD CLAIM DATA
# ============================================================

summary = get_claim_summary(selected_clinic, selected_claim)
metadata = get_metadata(selected_clinic, selected_claim)
attachments = list_attachments(selected_clinic, selected_claim)

# ============================================================
# CLAIM SUMMARY PANEL
# ============================================================

st.subheader("📄 Claim Summary")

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
                file_data = download_attachment(selected_clinic, selected_claim, filename)
                if file_data.get("status") == "success":
                    st.code(file_data["content"])
                else:
                    st.error("Download failed.")

st.markdown("---")

# ============================================================
# AUTOMATION TIMELINE
# ============================================================

st.subheader("🕒 Automation Timeline")

claim_events = get_claim_events(selected_clinic, selected_claim)

if not claim_events:
    st.info("No automation events for this claim.")
else:
    for event in claim_events:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with st.expander(f"{event['step']} — {timestamp}"):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
