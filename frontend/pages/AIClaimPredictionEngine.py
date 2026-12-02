import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

PREDICT_API = "http://localhost:8000/ai-predictor"
METADATA_API = "http://localhost:8000/claim-metadata"
ATTACH_API = "http://localhost:8000/claim-attachments"

st.set_page_config(
    page_title="AI Claim Prediction Engine",
    layout="wide"
)

st.title("🔮 AI Claim Prediction Engine")

st.caption(
    "Predict denial, underpayment, documentation failure, appeal success, and audit score forecast."
)

# ------------------------------------------------------------
# ACCESS CONTROL
# ------------------------------------------------------------

if "username" not in st.session_state:

    st.error(
        "Please login first."
    )

    st.stop()

subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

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


def run_prediction(
    clinic_id: str,
    claim_id: str,
    metadata: dict,
    attachments: dict
):
    try:
        response = requests.post(
            f"{PREDICT_API}/{clinic_id}/{claim_id}",
            json={
                "metadata": metadata,
                "attachments": attachments
            }
        )

        return response.json()

    except Exception:
        return {"status": "error"}


def get_prediction(
    clinic_id: str,
    claim_id: str
):
    try:
        response = requests.get(
            f"{PREDICT_API}/{clinic_id}/{claim_id}"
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
        "Enter a claim ID to generate predictions."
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

if metadata_result.get("status") != "success":

    st.error(
        "Metadata not found."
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

# ------------------------------------------------------------
# RUN PREDICTION
# ------------------------------------------------------------

if st.button(
    "🔮 Run Prediction",
    use_container_width=True
):

    result = run_prediction(
        clinic_id,
        claim_id,
        metadata,
        attachments
    )

    if result.get("status") == "success":

        st.success(
            "Prediction generated successfully."
        )

    else:

        st.error(
            "Prediction failed."
        )

st.markdown("---")

# ------------------------------------------------------------
# RESULTS
# ------------------------------------------------------------

st.subheader(
    "📊 Prediction Results"
)

pred_data = get_prediction(
    clinic_id,
    claim_id
)

if pred_data.get("status") != "success":

    st.info(
        "No prediction results available yet."
    )

else:

    pred = pred_data["prediction"]

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Denial Probability",
            pred.get(
                "denial_probability",
                "N/A"
            )
        )

        st.metric(
            "Underpayment Probability",
            pred.get(
                "underpayment_probability",
                "N/A"
            )
        )

        st.metric(
            "Documentation Failure",
            pred.get(
                "documentation_failure_probability",
                "N/A"
            )
        )

    with col2:

        st.metric(
            "Appeal Success Probability",
            pred.get(
                "appeal_success_probability",
                "N/A"
            )
        )

        st.metric(
            "Audit Score Forecast",
            pred.get(
                "audit_score_forecast",
                "N/A"
            )
        )

st.markdown("---")

st.info(
    "🔒 AI Prediction Engine requires an active subscription."
)