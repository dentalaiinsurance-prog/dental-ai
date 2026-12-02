import streamlit as st
import requests

EVENT_API = "http://localhost:8000/events"
METADATA_API = "http://localhost:8000/claim-metadata"
ANALYTICS_API = "http://localhost:8000/analytics"


# ============================================================
# LOAD CLINIC EVENTS
# ============================================================

def load_clinic_events(clinic_id: str):
    try:
        response = requests.get(f"{EVENT_API}/{clinic_id}")
        return response.json().get("events", [])
    except Exception:
        return []


# ============================================================
# LOAD CLAIM METADATA
# ============================================================

def load_clinic_claims(clinic_id: str):
    try:
        response = requests.get(f"{METADATA_API}/{clinic_id}")
        return response.json().get("metadata", {})
    except Exception:
        return {}


# ============================================================
# LOAD ANALYTICS
# ============================================================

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

st.title("⚠️ DSO Risk Dashboard")
st.caption("Cross-clinic risk intelligence: payer risk, clinic risk, claim risk, documentation risk, denial risk, underpayment risk, automation risk, and financial risk.")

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
# RISK AGGREGATION
# ============================================================

payer_risk = {}
clinic_risk = {}
claim_risk = {}

total_denials = sum(sum(reasons.values()) for reasons in denials.values())
total_underpaid = sum(data["total_underpaid"] for data in underpayments.values())

total_doc_failures = 0
total_automation_events = 0

for clinic_id in clinic_ids:
    events = load_clinic_events(clinic_id)
    clinic_claims = load_clinic_claims(clinic_id)

    clinic_denials = 0
    clinic_underpaid = 0
    clinic_doc_failures = 0
    clinic_automation = len(events)

    total_automation_events += clinic_automation

    for event in events:
        step = event["step"].lower()
        payer = event["step"].split("_")[0].upper()

        # Denial risk
        if "denial" in step:
            clinic_denials += 1
            payer_risk[payer] = payer_risk.get(payer, 0) + 1

        # Documentation risk
        if (
            "documentation" in step
            or "missing" in step
            or "required" in step
        ):
            clinic_doc_failures += 1
            total_doc_failures += 1
            payer_risk[payer] = payer_risk.get(payer, 0) + 1

        # Underpayment risk
        if "underpayment" in step:
            clinic_underpaid += 1
            payer_risk[payer] = payer_risk.get(payer, 0) + 1

    clinic_risk[clinic_id] = {
        "denials": clinic_denials,
        "underpaid": clinic_underpaid,
        "doc_failures": clinic_doc_failures,
        "automation": clinic_automation
    }

    # Claim-level risk
    for claim_id, meta in clinic_claims.items():
        billed = meta.get("billed_amount", 0)
        allowed = meta.get("allowed_amount", 0)
        paid = meta.get("paid_amount", 0)
        underpaid_amt = allowed - paid

        claim_risk[claim_id] = {
            "underpaid_amt": underpaid_amt,
            "clinic": clinic_id
        }


# ============================================================
# RISK SCORE (simple heuristic)
# ============================================================

risk_score = 100

risk_score -= min(total_denials * 0.5, 30)
risk_score -= min(total_doc_failures * 0.3, 30)
risk_score -= min(total_underpaid * 0.0005, 20)
risk_score -= min((len(payer_risk) * 2), 20)

risk_score = max(5, min(risk_score, 100))

# ============================================================
# SUMMARY PANEL
# ============================================================

st.subheader("📊 DSO Risk KPIs")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Denials", total_denials)
col2.metric("Documentation Failures", total_doc_failures)
col3.metric("Underpaid ($)", total_underpaid)
col4.metric("Risk Score", f"{risk_score}/100")

st.markdown("---")

# ============================================================
# CLINIC RISK TABLE
# ============================================================

st.subheader("🏥 Clinic Risk Comparison")

clinic_rows = []

for clinic_id, data in clinic_risk.items():
    clinic_rows.append({
        "Clinic": clinic_id,
        "Denials": data["denials"],
        "Underpayments": data["underpaid"],
        "Documentation Failures": data["doc_failures"],
        "Automation Events": data["automation"]
    })

st.dataframe(clinic_rows)

st.markdown("---")

# ============================================================
# PAYER RISK TABLE
# ============================================================

st.subheader("🏦 Payer Risk Comparison")

payer_rows = []

for payer, count in payer_risk.items():
    payer_rows.append({
        "Payer": payer,
        "Risk Events": count
    })

st.dataframe(payer_rows)

st.markdown("---")

# ============================================================
# CLAIM RISK TABLE
# ============================================================

st.subheader("📄 Claim-Level Financial Risk")

claim_rows = []

for claim_id, data in claim_risk.items():
    if data["underpaid_amt"] > 0:
        claim_rows.append({
            "Claim": claim_id,
            "Clinic": data["clinic"],
            "Underpaid ($)": data["underpaid_amt"]
        })

if claim_rows:
    st.dataframe(claim_rows)
else:
    st.info("No financially risky claims detected.")

st.markdown("---")

# ============================================================
# RISK INSIGHTS
# ============================================================

st.subheader("💡 Risk Insights")

insights = []

if total_denials > 20:
    insights.append("High denial volume — review payer documentation and coding alignment.")

if total_doc_failures > 20:
    insights.append("Documentation failures are driving risk — consider documentation automation.")

if total_underpaid > 5000:
    insights.append("Significant revenue leakage — underpayment recovery recommended.")

if len(payer_risk) > 10:
    insights.append("Many payers show risk signals — consider payer-specific automation packs.")

if risk_score < 60:
    insights.append("Overall risk score is moderate — review clinic workflows and payer behavior.")

if not insights:
    st.success("No major risk signals detected.")
else:
    for insight in insights:
        st.write(f"- {insight}")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
