import streamlit as st
import requests

ORCH_API = "http://localhost:8000/ai-orchestrator"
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

def register_clinic(clinic_id: str, claims: dict, schedule: dict):
    try:
        response = requests.post(
            f"{ORCH_API}/register-clinic/{clinic_id}",
            json={"claims": claims, "schedule": schedule}
        )
        return response.json()
    except Exception:
        return {"status": "error"}

def run_orchestration(clinic_id: str):
    try:
        response = requests.post(f"{ORCH_API}/run/{clinic_id}")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_state():
    try:
        response = requests.get(f"{ORCH_API}/state")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_clinic_state(clinic_id: str):
    try:
        response = requests.get(f"{ORCH_API}/clinic/{clinic_id}")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_logs():
    try:
        response = requests.get(f"{ORCH_API}/logs")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_kpis():
    try:
        response = requests.get(f"{ORCH_API}/kpis")
        return response.json()
    except Exception:
        return {"status": "error"}


# ============================================================
# PAGE UI
# ============================================================

st.title("🧭 AI Autonomous Orchestrator")
st.caption("Master controller for all autonomous RCM automation.")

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
# REGISTER CLINIC
# ============================================================

st.subheader("🏥 Register Clinic")

frequency = st.selectbox(
    "Schedule Frequency",
    ["hourly", "nightly", "realtime"]
)

schedule = {"frequency": frequency}

if st.button("Register Clinic"):
    result = register_clinic(clinic_id, claims_package, schedule)

    if result.get("status") == "success":
        st.success("Clinic registered.")
    else:
        st.error("Failed to register clinic.")

st.markdown("---")

# ============================================================
# RUN ORCHESTRATION
# ============================================================

st.subheader("🚀 Run Orchestration")

if st.button("Run Now"):
    result = run_orchestration(clinic_id)

    if result.get("status") == "success":
        st.success("Orchestration executed.")
    else:
        st.error("Orchestration failed.")

st.markdown("---")

# ============================================================
# GLOBAL STATE
# ============================================================

st.subheader("🌐 Global State")

state_data = get_state()

if state_data.get("status") == "success":
    st.json(state_data["state"])
else:
    st.info("No global state found.")

st.markdown("---")

# ============================================================
# CLINIC STATE
# ============================================================

st.subheader("🏥 Clinic State")

clinic_state = get_clinic_state(clinic_id)

if clinic_state.get("status") == "success":
    st.json(clinic_state["clinic"])
else:
    st.info("Clinic not registered.")

st.markdown("---")

# ============================================================
# GLOBAL LOGS
# ============================================================

st.subheader("📜 Global Logs")

logs_data = get_logs()

if logs_data.get("status") == "success":
    st.json(logs_data["logs"])
else:
    st.info("No logs found.")

st.markdown("---")

# ============================================================
# GLOBAL KPIS
# ============================================================

st.subheader("📊 Global KPIs")

kpis_data = get_kpis()

if kpis_data.get("status") == "success":
    st.json(kpis_data["kpis"])
else:
    st.info("No KPIs found.")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
