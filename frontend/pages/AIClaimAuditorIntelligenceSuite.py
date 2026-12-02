import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)
AUDIT_API = "http://localhost:8000/ai-auditor"
BATCH_API = "http://localhost:8000/ai-batch-auditor"
PREDICT_API = "http://localhost:8000/ai-predictor"
EVENT_API = "http://localhost:8000/events"
METADATA_API = "http://localhost:8000/claim-metadata"
ANALYTICS_API = "http://localhost:8000/analytics"


# ============================================================
# LOADERS
# ============================================================

def get_metadata(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{METADATA_API}/{clinic_id}/{claim_id}")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_attachments(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{METADATA_API}/{clinic_id}/{claim_id}")
        return response.json().get("attachments", {})
    except Exception:
        return {}

def get_audit(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{AUDIT_API}/{clinic_id}/{claim_id}")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_batch(clinic_id: str):
    try:
        response = requests.get(f"{BATCH_API}/{clinic_id}")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_prediction(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{PREDICT_API}/{clinic_id}/{claim_id}")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_events(clinic_id: str):
    try:
        response = requests.get(f"{EVENT_API}/{clinic_id}")
        return response.json().get("events", [])
    except Exception:
        return []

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

st.title("🧠 AI Claim Auditor Intelligence Suite")
st.caption("Unified audit, prediction, trend, risk, payer, and clinic intelligence.")

if "username" not in st.session_state:

    st.error(
        "Please login first."
    )

    st.stop()

subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

clinic_id = st.text_input("Clinic ID", "clinic_001")
claim_id = st.text_input("Claim ID", "CLAIM-12345")

st.markdown("---")

# ============================================================
# LOAD ALL DATA
# ============================================================

metadata_result = get_metadata(clinic_id, claim_id)
audit_result = get_audit(clinic_id, claim_id)
prediction_result = get_prediction(clinic_id, claim_id)
batch_result = get_batch(clinic_id)
events = get_events(clinic_id)
denials = load_denials()
underpayments = load_underpayments()

if metadata_result.get("status") != "success":
    st.error("Metadata not found.")
    st.stop()

metadata = metadata_result["metadata"]

# ============================================================
# EXECUTIVE SUMMARY
# ============================================================

st.subheader("📊 Executive Summary")

audit_score = audit_result.get("audit", {}).get("audit_score", "N/A")
denial_prob = prediction_result.get("prediction", {}).get("denial_probability", "N/A")
underpay_prob = prediction_result.get("prediction", {}).get("underpayment_probability", "N/A")
doc_fail_prob = prediction_result.get("prediction", {}).get("documentation_failure_probability", "N/A")
appeal_prob = prediction_result.get("prediction", {}).get("appeal_success_probability", "N/A")
forecast_score = prediction_result.get("prediction", {}).get("audit_score_forecast", "N/A")

col1, col2, col3, col4, col5, col6 = st.columns(6)

col1.metric("Audit Score", audit_score)
col2.metric("Denial Probability", denial_prob)
col3.metric("Underpayment Probability", underpay_prob)
col4.metric("Doc Failure Probability", doc_fail_prob)
col5.metric("Appeal Success", appeal_prob)
col6.metric("Forecast Score", forecast_score)

st.markdown("---")

# ============================================================
# AUDIT RESULTS
# ============================================================

st.subheader("🧩 Audit Results")

if audit_result.get("status") == "success":
    audit = audit_result["audit"]

    st.write("### Issues")
    for issue in audit["issues"]:
        st.write(f"- {issue}")

    st.write("### Flags")
    st.write(f"- Appeal Ready: {audit['appeal_ready']}")
    st.write(f"- Underpayment Likely: {audit['underpayment_likely']}")
    st.write(f"- Denial Likely: {audit['denial_likely']}")
else:
    st.info("No audit results found.")

st.markdown("---")

# ============================================================
# PREDICTION RESULTS
# ============================================================

st.subheader("🔮 Prediction Engine Results")

if prediction_result.get("status") == "success":
    pred = prediction_result["prediction"]

    st.metric("Denial Probability", pred["denial_probability"])
    st.metric("Underpayment Probability", pred["underpayment_probability"])
    st.metric("Documentation Failure Probability", pred["documentation_failure_probability"])
    st.metric("Appeal Success Probability", pred["appeal_success_probability"])
    st.metric("Audit Score Forecast", pred["audit_score_forecast"])
else:
    st.info("No prediction results found.")

st.markdown("---")

# ============================================================
# BATCH AUDIT RESULTS
# ============================================================

st.subheader("📦 Batch Audit Results")

if batch_result.get("status") == "success":
    for cid, audit in batch_result["results"].items():
        with st.expander(f"Claim {cid} — Score {audit['audit_score']}"):
            st.write("### Issues")
            for issue in audit["issues"]:
                st.write(f"- {issue}")
else:
    st.info("No batch audit results found.")

st.markdown("---")

# ============================================================
# TREND SIGNALS
# ============================================================

st.subheader("📈 Trend Signals")

trend_scores = []
trend_doc_failures = 0
trend_denials = 0
trend_underpayments = 0

if batch_result.get("status") == "success":
    for cid, audit in batch_result["results"].items():
        trend_scores.append(audit["audit_score"])

        if audit["denial_likely"]:
            trend_denials += 1

        if audit["underpayment_likely"]:
            trend_underpayments += 1

        for issue in audit["issues"]:
            if "missing" in issue.lower() or "documentation" in issue.lower():
                trend_doc_failures += 1

avg_score = sum(trend_scores) / len(trend_scores) if trend_scores else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Avg Audit Score", round(avg_score, 2))
col2.metric("Doc Failures", trend_doc_failures)
col3.metric("Denial Likely", trend_denials)
col4.metric("Underpayment Likely", trend_underpayments)

st.markdown("---")

# ============================================================
# RISK SIGNALS
# ============================================================

st.subheader("⚠️ Risk Signals")

risk_score = 100
risk_score -= min(trend_doc_failures * 2, 30)
risk_score -= min(trend_denials * 3, 30)
risk_score -= min(trend_underpayments * 3, 30)

risk_score = max(5, min(risk_score, 100))

st.metric("Risk Score", f"{risk_score}/100")

st.markdown("---")

# ============================================================
# PAYER INTELLIGENCE
# ============================================================

st.subheader("🏦 Payer Intelligence")

payer_rows = []

for payer in set(list(denials.keys()) + list(underpayments.keys())):
    payer_rows.append({
        "Payer": payer,
        "Denials": sum(denials.get(payer, {}).values()),
        "Underpayments": underpayments.get(payer, {}).get("count", 0),
        "Underpaid ($)": underpayments.get(payer, {}).get("total_underpaid", 0)
    })

st.dataframe(payer_rows)

st.markdown("---")

# ============================================================
# CLINIC INTELLIGENCE
# ============================================================

st.subheader("🏥 Clinic Intelligence")

clinic_rows = []

for event in events:
    payer = event["step"].split("_")[0].upper()
    clinic_rows.append({
        "Event": event["step"],
        "Payer": payer,
        "Result": event["result"]
    })

st.dataframe(clinic_rows)

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
