import streamlit as st
import requests

SCHED_API = "http://localhost:8000/ai-scheduler"
METADATA_API = "http://localhost:8000/claim-metadata"
ATTACH_API = "http://localhost:8000/claim-attachments"


# ============================================================
# API HELPERS
# ============================================================

def list_claims(clinic_id: str):
    try:
        response = requests.get(f"{METADATA_API}/{clinic_id}")
        return response.json().get("metadata", {})
    except Exception:
        return {}

def list_attachments(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{ATTACH_API}/{clinic_id}/{claim_id}")
        return response.json().get("attachments", [])
    except Exception:
        return []

def get_attachment_data(clinic_id: str, claim_id: str, filename: str):
    try:
        response = requests.get(f"{ATTACH_API}/{clinic_id}/{claim_id}/download/{filename}")
        return response.json()
    except Exception:
        return {"status": "error"}

def create_schedule(clinic_id: str, frequency: str, claims: dict):
    try:
        response = requests.post(
            f"{SCHED_API}/create/{clinic_id}",
            json={"frequency": frequency, "claims": claims}
        )
        return response.json()
    except Exception:
        return {"status": "error"}

def run_schedule_now(clinic_id: str):
    try:
        response = requests.post(f"{SCHED_API}/run/{clinic_id}")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_schedule(clinic_id: str):
    try:
        response = requests.get(f"{SCHED_API}/schedule/{clinic_id}")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_history(clinic_id: str):
    try:
        response = requests.get(f"{SCHED_API}/history/{clinic_id}")
        return response.json()
    except Exception:
        return {"status": "error"}


# ============================================================
# PAGE UI
# ============================================================

st.title("⏱️ AI Autonomous Scheduler")
st.caption("Automatically runs the full autonomous pipeline on a schedule.")

clinic_id = st.text_input("Clinic ID", "clinic_001")

st.markdown("---")

# ============================================================
# LOAD CLAIMS
# ============================================================

claims_metadata = list_claims(clinic_id)

if not claims_metadata:
    st.info("No claims found for this clinic.")
    st.stop()

st.success(f"Loaded {len(claims_metadata)} claims.")

# ============================================================
# BUILD CLAIM PACKAGE
# ============================================================

claims_package = {}

for claim_id, metadata in claims_metadata.items():
    attachments_list = list_attachments(clinic_id, claim_id)

    attachments = {}
    for filename in attachments_list:
        file_data = get_attachment_data(clinic_id, claim_id, filename)
        if file_data.get("status") == "success":
            attachments[filename] = file_data

    claims_package[claim_id] = {
        "metadata": metadata,
        "attachments": attachments
    }

# ============================================================
# CREATE SCHEDULE
# ============================================================

st.subheader("📅 Create Schedule")

frequency = st.selectbox(
    "Frequency",
    ["hourly", "nightly", "realtime"]
)

if st.button("Create Schedule"):
    result = create_schedule(clinic_id, frequency, claims_package)

    if result.get("status") == "success":
        st.success("Schedule created.")
    else:
        st.error("Failed to create schedule.")

st.markdown("---")

# ============================================================
# RUN SCHEDULE NOW
# ============================================================

st.subheader("🚀 Run Schedule Now")

if st.button("Run Now"):
    result = run_schedule_now(clinic_id)

    if result.get("status") == "success":
        st.success("Schedule executed.")
    else:
        st.error("Schedule run failed.")

st.markdown("---")

# ============================================================
# VIEW SCHEDULE
# ============================================================

st.subheader("📋 Current Schedule")

schedule_data = get_schedule(clinic_id)

if schedule_data.get("status") == "success":
    st.json(schedule_data["schedule"])
else:
    st.info("No schedule found.")

st.markdown("---")

# ============================================================
# VIEW HISTORY
# ============================================================

st.subheader("📜 Execution History")

history_data = get_history(clinic_id)

if history_data.get("status") == "success":
    st.json(history_data["history"])
else:
    st.info("No history found.")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
