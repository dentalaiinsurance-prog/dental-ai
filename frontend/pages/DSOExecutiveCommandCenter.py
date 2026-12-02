import streamlit as st
import requests

EVENT_API = "http://localhost:8000/events"
METADATA_API = "http://localhost:8000/claim-metadata"
ANALYTICS_API = "http://localhost:8000/analytics"


# ============================================================
# LOADERS
# ============================================================

def load_clinic_events(clinic_id: str):
    try:
        response = requests.get(f"{EVENT_API}/{clinic_id}")
        return response.json().get("events", [])
    except Exception:
        return []

def load_clinic_claims(clinic_id: str):
    try:
        response = requests.get(f"{METADATA_API}/{clinic_id}")
        return response.json().get("metadata", {})
    except Exception:
        return {}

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

st.title("🧭 DSO Executive Command Center")
st.caption("Unified financial, automation, documentation, payer, and risk intelligence for the entire DSO.")

clinic_list_text = st.text_area(
    "Enter clinic IDs (one per line)",
    "clinic_001\nclinic_002\nclinic_003"
)

clinic_ids = [c.strip() for c in clinic_list_text.split("\n") if c.strip()]

st.markdown("---")


# ============================================================
# LOAD GLOBAL ANALYTICS
# ============================================================

denials = load_denials()
underpayments = load_underpayments()


# ============================================================
# EXECUTIVE KPIs
# ============================================================

total_billed = 0
total_allowed = 0
total_paid = 0
total_underpaid = 0
total_automation_events = 0
total_doc_failures = 0

payer_automation = {}
payer_doc_failures = {}

for clinic_id in clinic_ids:
    claims = load_clinic_claims(clinic_id)
    events = load_clinic_events(clinic_id)

    total_automation_events += len(events)

    for claim_id, meta in claims.items():
        total_billed += meta.get("billed_amount", 0)
        total_allowed += meta.get("allowed_amount", 0)
        total_paid += meta.get("paid_amount", 0)

    for event in events:
        step = event["step"].lower()
        payer = event["step"].split("_")[0].upper()

        payer_automation[payer] = payer_automation.get(payer, 0) + 1

        if (
            "documentation" in step
            or "missing" in step
            or "required" in step
        ):
            total_doc_failures += 1
            payer_doc_failures[payer] = payer_doc_failures.get(payer, 0) + 1

total_underpaid = total_allowed - total_paid
recoverable_revenue = sum(data["total_underpaid"] for data in underpayments.values())


# ============================================================
# EXECUTIVE KPI PANEL
# ============================================================

st.subheader("📊 Executive KPIs")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Billed ($)", total_billed)
col2.metric("Total Allowed ($)", total_allowed)
col3.metric("Total Paid ($)", total_paid)
col4.metric("Underpaid ($)", total_underpaid)
col5.metric("Recoverable ($)", recoverable_revenue)

st.markdown("---")


# ============================================================
# AUTOMATION PANEL
# ============================================================

st.subheader("🤖 Automation Overview")

col1, col2 = st.columns(2)

col1.metric("Automation Events", total_automation_events)
col2.metric("Automated Payers", len(payer_automation))

st.write("### Payer Automation Coverage")
payer_rows = [{"Payer": p, "Automation Events": c} for p, c in payer_automation.items()]
st.dataframe(payer_rows)

st.markdown("---")


# ============================================================
# DOCUMENTATION PANEL
# ============================================================

st.subheader("📂 Documentation Overview")

col1, col2 = st.columns(2)

col1.metric("Documentation Failures", total_doc_failures)
col2.metric("Payers With Doc Issues", len(payer_doc_failures))

st.write("### Payer Documentation Failures")
payer_doc_rows = [{"Payer": p, "Doc Failures": c} for p, c in payer_doc_failures.items()]
st.dataframe(payer_doc_rows)

st.markdown("---")


# ============================================================
# PAYER PERFORMANCE PANEL
# ============================================================

st.subheader("🏦 Payer Performance")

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
# RISK PANEL
# ============================================================

st.subheader("⚠️ Risk Overview")

risk_score = 100
risk_score -= min(sum(sum(reasons.values()) for reasons in denials.values()) * 0.5, 30)
risk_score -= min(total_doc_failures * 0.3, 30)
risk_score -= min(total_underpaid * 0.0005, 20)
risk_score -= min(len(payer_doc_failures) * 2, 20)
risk_score = max(5, min(risk_score, 100))

st.metric("Risk Score", f"{risk_score}/100")

st.markdown("---")


# ============================================================
# CLINIC COMPARISON PANEL
# ============================================================

st.subheader("🏥 Clinic Comparison")

clinic_rows = []

for clinic_id in clinic_ids:
    claims = load_clinic_claims(clinic_id)
    events = load_clinic_events(clinic_id)

    billed = sum(meta.get("billed_amount", 0) for meta in claims.values())
    allowed = sum(meta.get("allowed_amount", 0) for meta in claims.values())
    paid = sum(meta.get("paid_amount", 0) for meta in claims.values())
    underpaid_amt = allowed - paid

    clinic_rows.append({
        "Clinic": clinic_id,
        "Billed ($)": billed,
        "Allowed ($)": allowed,
        "Paid ($)": paid,
        "Underpaid ($)": underpaid_amt,
        "Automation Events": len(events),
        "Doc Failures": sum(
            1 for e in events
            if "documentation" in e["step"].lower()
            or "missing" in e["step"].lower()
            or "required" in e["step"].lower()
        )
    })

st.dataframe(clinic_rows)

st.markdown("---")


# ============================================================
# EXECUTIVE INSIGHTS
# ============================================================

st.subheader("💡 Executive Insights")

insights = []

if total_underpaid > 5000:
    insights.append("Significant revenue leakage — underpayment recovery recommended.")

if total_doc_failures > 20:
    insights.append("Documentation failures are driving denials — documentation automation recommended.")

if len(payer_doc_failures) > 5:
    insights.append("Multiple payers show documentation gaps — payer-specific automation packs recommended.")

if total_automation_events < 50:
    insights.append("Automation maturity is low — expand automation coverage.")

if risk_score < 60:
    insights.append("Overall risk score is moderate — review payer behavior and clinic workflows.")

if not insights:
    st.success("No major executive risks detected.")
else:
    for insight in insights:
        st.write(f"- {insight}")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
