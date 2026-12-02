import streamlit as st
import requests

PIPELINE_API = "http://localhost:8000/ai-autonomous"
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

def run_pipeline(clinic_id: str, claims: dict):
    try:
        response = requests.post(f"{PIPELINE_API}/{clinic_id}", json={"claims": claims})
        return response.json()
    except Exception:
        return {"status": "error"}

def get_pipeline_results(clinic_id: str):
    try:
        response = requests.get(f"{PIPELINE_API}/{clinic_id}")
        return response.json()
    except Exception:
        return {"status": "error"}


# ============================================================
# PAGE UI
# ============================================================

st.title("🚀 AI Claim Autonomous Pipeline")
st.caption("Fully autonomous audit → prediction → auto-fix → auto-submit pipeline.")

clinic_id = st.text_input("Clinic ID", "clinic_001")

st.markdown("---")

# ============================================================
# LOAD ALL CLAIMS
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
# RUN PIPELINE
# ============================================================

if st.button("Run Autonomous Pipeline"):
    result = run_pipeline(clinic_id, claims_package)

    if result.get("status") == "success":
        st.success("Autonomous pipeline completed.")
    else:
        st.error("Pipeline failed.")

st.markdown("---")

# ============================================================
# SHOW RESULTS
# ============================================================

st.subheader("📊 Autonomous Pipeline Results")

pipeline_data = get_pipeline_results(clinic_id)

if pipeline_data.get("status") != "success":
    st.info("No pipeline results yet.")
else:
    results = pipeline_data["results"]

    for claim_id, data in results.items():
        with st.expander(f"Claim {claim_id}"):
            st.write("### Audit")
            st.json(data["audit"])

            st.write("### Prediction")
            st.json(data["prediction"])

            st.write("### Auto-Fix")
            st.json(data["fixes"])

            st.write("### Auto-Submit")
            st.json(data["submissions"])

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
