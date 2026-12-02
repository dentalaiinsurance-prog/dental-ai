import streamlit as st
import requests
from datetime import datetime

BATCH_API = "http://localhost:8000/ai-batch-auditor"
EVENT_API = "http://localhost:8000/events"
ANALYTICS_API = "http://localhost:8000/analytics"


# ============================================================
# LOADERS
# ============================================================

def load_batch_results(clinic_id: str):
    try:
        response = requests.get(f"{BATCH_API}/{clinic_id}")
        return response.json().get("results", {})
    except Exception:
        return {}

def load_clinic_events(clinic_id: str):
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

st.title("📈 AI Claim Auditor Trend Dashboard")
st.caption("Audit score trends, documentation trends, denial trends, underpayment trends, and risk trends across the DSO.")

clinic_list_text = st.text_area(
    "Enter clinic IDs (one per line)",
    "clinic_001\nclinic_002\nclinic_003"
)

clinic_ids = [c.strip() for c in clinic_list_text.split("\n") if c.strip()]

st.markdown("---")


# ============================================================
# LOAD DATA
# ============================================================

denials = load_denials()
underpayments = load_underpayments()

# ============================================================
# TREND AGGREGATION
# ============================================================

trend_rows = []
clinic_trends = {}
payer_trends = {}

for clinic_id in clinic_ids:
    batch_results = load_batch_results(clinic_id)
    events = load_clinic_events(clinic_id)

    clinic_scores = []
    clinic_doc_failures = 0
    clinic_denials = 0
    clinic_underpayments = 0

    for claim_id, audit in batch_results.items():
        clinic_scores.append(audit["audit_score"])

        if audit["denial_likely"]:
            clinic_denials += 1

        if audit["underpayment_likely"]:
            clinic_underpayments += 1

        for issue in audit["issues"]:
            if "missing" in issue.lower() or "documentation" in issue.lower():
                clinic_doc_failures += 1

    avg_score = sum(clinic_scores) / len(clinic_scores) if clinic_scores else 0

    clinic_trends[clinic_id] = {
        "avg_score": avg_score,
        "doc_failures": clinic_doc_failures,
        "denials": clinic_denials,
        "underpayments": clinic_underpayments
    }

    trend_rows.append({
        "Clinic": clinic_id,
        "Avg Audit Score": avg_score,
        "Documentation Failures": clinic_doc_failures,
        "Denial Likely Count": clinic_denials,
        "Underpayment Likely Count": clinic_underpayments
    })

    # Payer trend aggregation
    for event in events:
        payer = event["step"].split("_")[0].upper()
        payer_trends[payer] = payer_trends.get(payer, 0) + 1


# ============================================================
# TREND SUMMARY PANEL
# ============================================================

st.subheader("📊 Trend Summary")

total_scores = [c["avg_score"] for c in clinic_trends.values()]
overall_avg_score = sum(total_scores) / len(total_scores) if total_scores else 0

total_doc_failures = sum(c["doc_failures"] for c in clinic_trends.values())
total_denials = sum(c["denials"] for c in clinic_trends.values())
total_underpayments = sum(c["underpayments"] for c in clinic_trends.values())

col1, col2, col3, col4 = st.columns(4)

col1.metric("Overall Avg Score", round(overall_avg_score, 2))
col2.metric("Documentation Failures", total_doc_failures)
col3.metric("Denial Likely", total_denials)
col4.metric("Underpayment Likely", total_underpayments)

st.markdown("---")


# ============================================================
# CLINIC TREND TABLE
# ============================================================

st.subheader("🏥 Clinic Audit Trend Comparison")

st.dataframe(trend_rows)

st.markdown("---")


# ============================================================
# PAYER TREND TABLE
# ============================================================

st.subheader("🏦 Payer Audit Trend Signals")

payer_rows = []

for payer, count in payer_trends.items():
    payer_rows.append({
        "Payer": payer,
        "Audit-Related Events": count
    })

st.dataframe(payer_rows)

st.markdown("---")


# ============================================================
# HEATMAP (TEXT-BASED)
# ============================================================

st.subheader("🔥 Audit Heatmap (Text-Based)")

for clinic_id, data in clinic_trends.items():
    score = data["avg_score"]
    if score >= 85:
        heat = "🟩 Excellent"
    elif score >= 70:
        heat = "🟨 Moderate"
    else:
        heat = "🟥 High Risk"

    st.write(f"**{clinic_id}** — {heat}")

st.markdown("---")


# ============================================================
# TREND INSIGHTS
# ============================================================

st.subheader("💡 Trend Insights")

insights = []

if overall_avg_score < 70:
    insights.append("Audit scores trending low — documentation and coding review recommended.")

if total_doc_failures > 20:
    insights.append("Documentation failures trending upward — documentation automation recommended.")

if total_denials > 10:
    insights.append("Denial likelihood increasing — payer-specific rule automation recommended.")

if total_underpayments > 10:
    insights.append("Underpayment likelihood trending upward — underpayment recovery automation recommended.")

if len(payer_trends) > 10:
    insights.append("Many payers showing audit activity — payer automation packs recommended.")

if not insights:
    st.success("No major negative trends detected.")
else:
    for insight in insights:
        st.write(f"- {insight}")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
