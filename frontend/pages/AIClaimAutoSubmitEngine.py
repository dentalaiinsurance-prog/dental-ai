import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

AUTOFIX_API = "http://localhost:8000/ai-autofix"
AUTOSUBMIT_API = "http://localhost:8000/ai-autosubmit"
AUDIT_API = "http://localhost:8000/ai-auditor"
METADATA_API = "http://localhost:8000/claim-metadata"
ATTACH_API = "http://localhost:8000/claim-attachments"

# ============================================================
# ACCESS CONTROL
# ============================================================

st.set_page_config(
    page_title="AI Claim Auto-Submit Engine",
    layout="wide"
)

st.title("📤 AI Claim Auto-Submit Engine")

st.caption(
    "Automatically submits corrected claims, appeals, underpayment packets, denial packets, and documentation requests."
)

if "username" not in st.session_state:

    st.error(
        "Please login first."
    )

    st.stop()

subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

st.markdown("---")

# ============================================================
# API HELPERS
# ============================================================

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


def get_autofix(clinic_id: str, claim_id: str):
    try:
        response = requests.get(
            f"{AUTOFIX_API}/{clinic_id}/{claim_id}"
        )
        return response.json()
    except Exception:
        return {"status": "error"}


def run_autosubmit(
    clinic_id: str,
    claim_id: str,
    metadata: dict,
    fixes: dict,
    audit: dict
):
    try:
        response = requests.post(
            f"{AUTOSUBMIT_API}/{clinic_id}/{claim_id}",
            json={
                "metadata": metadata,
                "fixes": fixes,
                "audit": audit
            }
        )

        return response.json()

    except Exception:
        return {"status": "error"}


def get_autosubmit(
    clinic_id: str,
    claim_id: str
):
    try:
        response = requests.get(
            f"{AUTOSUBMIT_API}/{clinic_id}/{claim_id}"
        )

        return response.json()

    except Exception:
        return {"status": "error"}


# ============================================================
# PAGE INPUTS
# ============================================================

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
        "Enter a claim ID to auto-submit."
    )

    st.stop()

# ============================================================
# LOAD METADATA + ATTACHMENTS + AUDIT + AUTO-FIX
# ============================================================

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

autofix_result = get_autofix(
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
        "Audit results not found. Run audit first."
    )

    st.stop()

if autofix_result.get("status") != "success":

    st.error(
        "Auto-fix results not found. Run auto-fix first."
    )

    st.stop()

metadata = metadata_result["metadata"]
audit = audit_result["audit"]
fixes = autofix_result["fixes"]

attachments = {}

for filename in attachments_list:

    file_data = get_attachment_data(
        clinic_id,
        claim_id,
        filename
    )

    if file_data.get("status") == "success":

        attachments[filename] = file_data

# ============================================================
# RUN AUTO-SUBMIT
# ============================================================

if st.button(
    "Run Auto-Submit"
):

    result = run_autosubmit(
        clinic_id,
        claim_id,
        metadata,
        fixes,
        audit
    )

    if result.get("status") == "success":

        st.success(
            "Auto-submit completed."
        )

    else:

        st.error(
            "Auto-submit failed."
        )

st.markdown("---")

# ============================================================
# SHOW AUTO-SUBMIT RESULTS
# ============================================================

st.subheader(
    "📊 Auto-Submit Results"
)

submit_data = get_autosubmit(
    clinic_id,
    claim_id
)

if submit_data.get("status") != "success":

    st.info(
        "No auto-submit results yet."
    )

else:

    submissions = submit_data["submissions"]

    for key, value in submissions.items():

        with st.expander(
            key.replace("_", " ").title()
        ):

            st.code(value)

st.markdown("---")

st.info(
    "🔒 This AI feature requires an active subscription."
)

# ============================================================
# END OF FILE
# ============================================================