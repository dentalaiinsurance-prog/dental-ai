import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

AUDIT_API = "http://localhost:8000/ai-auditor"
AUTOFIX_API = "http://localhost:8000/ai-autofix"
METADATA_API = "http://localhost:8000/claim-metadata"
ATTACH_API = "http://localhost:8000/claim-attachments"

# ------------------------------------------------------------
# ACCESS CONTROL
# ------------------------------------------------------------

st.set_page_config(
    page_title="AI Claim Auto-Fix Engine",
    layout="wide"
)

st.title("🛠️ AI Claim Auto-Fix Engine")

if "username" not in st.session_state:

    st.error("Please login first.")

    st.stop()

subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

st.caption(
    "Automatically fixes documentation, coding, narratives, appeals, and underpayment issues."
)

st.markdown("---")

# ------------------------------------------------------------
# API HELPERS
# ------------------------------------------------------------

def get_metadata(clinic_id: str, claim_id: str):
    try:
        response = requests.get(
            f"{METADATA_API}/{clinic_id}/{claim_id}"
        )
        return response.json()
    except Exception:
        return {"status": "error"}


def list_attachments(clinic_id: str, claim_id: str):
    try:
        response = requests.get(
            f"{ATTACH_API}/{clinic_id}/{claim_id}"
        )
        return response.json().get(
            "attachments",
            []
        )
    except Exception:
        return []


def get_attachment_data(
    clinic_id: str,
    claim_id: str,
    filename: str
):
    try:
        response = requests.get(
            f"{ATTACH_API}/{clinic_id}/{claim_id}/download/{filename}"
        )
        return response.json()
    except Exception:
        return {"status": "error"}


def get_audit(clinic_id: str, claim_id: str):
    try:
        response = requests.get(
            f"{AUDIT_API}/{clinic_id}/{claim_id}"
        )
        return response.json()
    except Exception:
        return {"status": "error"}


def run_autofix(
    clinic_id: str,
    claim_id: str,
    metadata: dict,
    attachments: dict,
    audit: dict
):
    try:
        response = requests.post(
            f"{AUTOFIX_API}/{clinic_id}/{claim_id}",
            json={
                "metadata": metadata,
                "attachments": attachments,
                "audit": audit,
            }
        )

        return response.json()

    except Exception:
        return {"status": "error"}


def get_autofix(
    clinic_id: str,
    claim_id: str
):
    try:
        response = requests.get(
            f"{AUTOFIX_API}/{clinic_id}/{claim_id}"
        )

        return response.json()

    except Exception:
        return {"status": "error"}


# ------------------------------------------------------------
# PAGE INPUTS
# ------------------------------------------------------------

clinic_id = st.text_input(
    "Clinic ID",
    "clinic_001"
)

claim_id = st.text_input(
    "Claim ID",
    "CLAIM-12345"
)

st.markdown("---")

if not claim_id:

    st.info(
        "Enter a claim ID to auto-fix."
    )

    st.stop()

# ------------------------------------------------------------
# LOAD DATA
# ------------------------------------------------------------

metadata_result = get_metadata(
    clinic_id,
    claim_id
)

attachments_list = list_attachments(
    clinic_id,
    claim_id
)

audit_result = get_audit(
    clinic_id,
    claim_id
)

if metadata_result.get("status") != "success":

    st.error(
        "Metadata not found."
    )

    st.stop()

if audit_result.get("status") != "success":

    st.error(
        "Audit results not found. Run an audit first."
    )

    st.stop()

metadata = metadata_result["metadata"]

attachments = {}

for filename in attachments_list:

    file_data = get_attachment_data(
        clinic_id,
        claim_id,
        filename
    )

    if file_data.get("status") == "success":

        attachments[filename] = file_data

audit = audit_result["audit"]

# ------------------------------------------------------------
# RUN AUTO-FIX
# ------------------------------------------------------------

if st.button(
    "🚀 Run Auto-Fix",
    use_container_width=True
):

    result = run_autofix(
        clinic_id,
        claim_id,
        metadata,
        attachments,
        audit
    )

    if result.get("status") == "success":

        st.success(
            "Auto-fix completed successfully."
        )

    else:

        st.error(
            "Auto-fix failed."
        )

st.markdown("---")

# ------------------------------------------------------------
# RESULTS
# ------------------------------------------------------------

st.subheader(
    "📊 Auto-Fix Results"
)

fix_data = get_autofix(
    clinic_id,
    claim_id
)

if fix_data.get("status") != "success":

    st.info(
        "No auto-fix results available yet."
    )

else:

    fixes = fix_data["fixes"]

    for key, value in fixes.items():

        with st.expander(
            key.replace("_", " ").title()
        ):

            st.code(value)

st.markdown("---")

st.info(
    "🔒 This AI feature requires an active subscription."
)