import streamlit as st
import requests

API_BASE = "http://localhost:8000/claim-metadata"


# ============================================================
# API CALLS
# ============================================================

def save_metadata(clinic_id: str, claim_id: str, metadata: dict):
    try:
        response = requests.post(f"{API_BASE}/{clinic_id}/{claim_id}", json=metadata)
        return response.json()
    except Exception:
        return {"status": "error", "message": "API unavailable"}


def get_metadata(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{API_BASE}/{clinic_id}/{claim_id}")
        return response.json()
    except Exception:
        return {"status": "error", "message": "API unavailable"}


def delete_metadata(clinic_id: str, claim_id: str):
    try:
        response = requests.delete(f"{API_BASE}/{clinic_id}/{claim_id}")
        return response.json()
    except Exception:
        return {"status": "error", "message": "API unavailable"}


def list_claims(clinic_id: str):
    try:
        response = requests.get(f"{API_BASE}/{clinic_id}")
        return response.json()
    except Exception:
        return {"status": "error", "claims": []}


# ============================================================
# PAGE UI
# ============================================================

st.title("📄 Claim Metadata Manager")
st.caption("Create, edit, and view claim metadata.")

clinic_id = st.text_input("Clinic ID", "clinic_001")

st.markdown("---")

# ============================================================
# CLAIM LIST
# ============================================================

st.subheader("📋 Existing Claims")

claim_list_data = list_claims(clinic_id)
claims = claim_list_data.get("claims", [])

if not claims:
    st.info("No claims found for this clinic.")
else:
    st.write("Claims:")
    for c in claims:
        st.write(f"- {c}")

st.markdown("---")

# ============================================================
# CLAIM METADATA FORM
# ============================================================

st.subheader("📝 Claim Metadata Form")

claim_id = st.text_input("Claim ID")

patient_name = st.text_input("Patient Name")
provider_name = st.text_input("Provider Name")
payer = st.text_input("Payer")

cdt_codes = st.text_area("CDT Codes (comma-separated)")
billed_amount = st.number_input("Billed Amount", min_value=0.0, step=1.0)
allowed_amount = st.number_input("Allowed Amount", min_value=0.0, step=1.0)
paid_amount = st.number_input("Paid Amount", min_value=0.0, step=1.0)

submission_date = st.text_input("Submission Date (YYYY-MM-DD)")
claim_status = st.selectbox("Claim Status", ["Submitted", "Processing", "Paid", "Denied", "Underpaid"])

notes = st.text_area("Notes")
attachments = st.text_area("Attachment Metadata (JSON or text)")

if st.button("Save Metadata"):
    if not claim_id:
        st.error("Claim ID is required.")
    else:
        metadata = {
            "patient_name": patient_name,
            "provider_name": provider_name,
            "payer": payer,
            "cdt_codes": [c.strip() for c in cdt_codes.split(",") if c.strip()],
            "billed_amount": billed_amount,
            "allowed_amount": allowed_amount,
            "paid_amount": paid_amount,
            "submission_date": submission_date,
            "claim_status": claim_status,
            "notes": notes,
            "attachments": attachments
        }

        result = save_metadata(clinic_id, claim_id, metadata)

        if result.get("status") == "success":
            st.success("Claim metadata saved.")
        else:
            st.error(result.get("message", "Error saving metadata"))

st.markdown("---")

# ============================================================
# VIEW METADATA
# ============================================================

st.subheader("🔍 View Claim Metadata")

view_claim_id = st.text_input("Claim ID to View")

if st.button("Load Metadata"):
    result = get_metadata(clinic_id, view_claim_id)

    if result.get("status") == "success":
        st.json(result["metadata"])
    else:
        st.error(result.get("message", "Metadata not found"))

st.markdown("---")

# ============================================================
# DELETE METADATA
# ============================================================

st.subheader("🗑️ Delete Claim Metadata")

delete_claim_id = st.text_input("Claim ID to Delete")

if st.button("Delete Metadata"):
    result = delete_metadata(clinic_id, delete_claim_id)

    if result.get("status") == "success":
        st.success("Claim metadata deleted.")
    else:
        st.error(result.get("message", "Error deleting metadata"))

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
