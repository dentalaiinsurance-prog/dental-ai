import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

BATCH_API = "http://localhost:8000/ai-batch-auditor"
METADATA_API = "http://localhost:8000/claim-metadata"
ATTACH_API = "http://localhost:8000/claim-attachments"

# ============================================================
# ACCESS CONTROL
# ============================================================

st.set_page_config(
    page_title="AI Claim Batch Auditor",
    layout="wide"
)

st.title("🧠 AI Claim Batch Auditor")

st.caption(
    "Audit every claim in the clinic automatically."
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

def list_claims(clinic_id: str):
    try:
        response = requests.get(
            f"{METADATA_API}/{clinic_id}"
        )
        return response.json().get(
            "metadata",
            {}
        )
    except Exception:
        return {}


def list_attachments(
    clinic_id: str,
    claim_id: str
):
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


def run_batch(
    clinic_id: str,
    claims: dict
):
    try:
        response = requests.post(
            f"{BATCH_API}/{clinic_id}",
            json={"claims": claims}
        )
        return response.json()
    except Exception:
        return {"status": "error"}


def get_batch_results(
    clinic_id: str
):
    try:
        response = requests.get(
            f"{BATCH_API}/{clinic_id}"
        )
        return response.json()
    except Exception:
        return {"status": "error"}

# ============================================================
# PAGE UI
# ============================================================

clinic_id = st.text_input(
    "Clinic ID",
    "clinic_001"
)

st.markdown("---")

# ============================================================
# LOAD ALL CLAIMS
# ============================================================

claims_metadata = list_claims(
    clinic_id
)

if not claims_metadata:

    st.info(
        "No claims found for this clinic."
    )

    st.stop()

st.success(
    f"Loaded {len(claims_metadata)} claims."
)

# ============================================================
# BUILD CLAIM DATA PACKAGE
# ============================================================

claims_package = {}

for claim_id, metadata in claims_metadata.items():

    attachments_list = list_attachments(
        clinic_id,
        claim_id
    )

    attachments = {}

    for filename in attachments_list:

        file_data = get_attachment_data(
            clinic_id,
            claim_id,
            filename
        )

        if file_data.get("status") == "success":

            attachments[filename] = file_data

    claims_package[claim_id] = {
        "metadata": metadata,
        "attachments": attachments
    }

# ============================================================
# RUN BATCH AUDIT
# ============================================================

if st.button(
    "Run Batch Audit"
):

    result = run_batch(
        clinic_id,
        claims_package
    )

    if result.get("status") == "success":

        st.success(
            "Batch audit completed."
        )

    else:

        st.error(
            "Batch audit failed."
        )

st.markdown("---")

# ============================================================
# SHOW RESULTS
# ============================================================

st.subheader(
    "📊 Batch Audit Results"
)

batch_results = get_batch_results(
    clinic_id
)

if batch_results.get("status") != "success":

    st.info(
        "No batch audit results yet."
    )

else:

    results = batch_results["results"]

    for claim_id, audit in results.items():

        with st.expander(
            f"Claim {claim_id} — Score {audit['audit_score']}"
        ):

            st.write(
                "### Issues"
            )

            for issue in audit["issues"]:

                st.write(
                    f"- {issue}"
                )

            st.write(
                "### Flags"
            )

            st.write(
                f"- Appeal Ready: {audit['appeal_ready']}"
            )

            st.write(
                f"- Underpayment Likely: {audit['underpayment_likely']}"
            )

            st.write(
                f"- Denial Likely: {audit['denial_likely']}"
            )

st.markdown("---")

st.info(
    "🔒 This AI feature requires an active subscription."
)

# ============================================================
# END OF FILE
# ============================================================