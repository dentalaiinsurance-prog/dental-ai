import streamlit as st
import requests

ORCH_API = "http://localhost:8000/ai-orchestrator"


# ============================================================
# API HELPERS
# ============================================================

def get_state():
    try:
        response = requests.get(f"{ORCH_API}/state")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_logs():
    try:
        response = requests.get(f"{ORCH_API}/logs")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_kpis():
    try:
        response = requests.get(f"{ORCH_API}/kpis")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_clinic_state(clinic_id: str):
    try:
        response = requests.get(f"{ORCH_API}/clinic/{clinic_id}")
        return response.json()
    except Exception:
        return {"status": "error"}


# ============================================================
# PAGE UI
# ============================================================

st.title("🏢 AI Autonomous Enterprise Dashboard")
st.caption("Enterprise-level automation intelligence across all DSOs, regions, and clinics.")

st.markdown("---")

# ============================================================
# LOAD GLOBAL STATE
# ============================================================

state_data = get_state()

if state_data.get("status") != "success":
    st.error("Unable to load enterprise automation state.")
    st.stop()

state = state_data["state"]
clinics = state.get("clinics", {})
global_kpis = state.get("global_kpis", {})
global_logs = state.get("global_logs", [])

# ============================================================
# ENTERPRISE SUMMARY PANEL
# ============================================================

st.subheader("📊 Enterprise Automation Summary")

total_clinics = len(clinics)
total_claims = global_kpis.get("total_claims_processed", 0)
total_submissions = global_kpis.get("total_submissions", 0)
total_issues_fixed = global_kpis.get("total_issues_fixed", 0)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Clinics Registered", total_clinics)
col2.metric("Claims Processed", total_claims)
col3.metric("Issues Fixed", total_issues_fixed)
col4.metric("Submissions", total_submissions)

st.markdown("---")

# ============================================================
# ENTERPRISE COVERAGE PANEL
# ============================================================

st.subheader("🛰️ Enterprise Automation Coverage")

coverage_rows = []

for cid, data in clinics.items():
    claims = data.get("claims", {})
    history = data.get("history", {})

    coverage_rows.append({
        "Clinic": cid,
        "Claims Registered": len(claims),
        "Runs Completed": len(history)
    })

st.dataframe(coverage_rows)

st.markdown("---")

# ============================================================
# ENTERPRISE HEALTH PANEL
# ============================================================

st.subheader("❤️ Enterprise Automation Health")

health_score = 100

# Simple heuristic
health_score -= min(global_kpis.get("total_denial_resolutions", 0) * 2, 30)
health_score -= min(global_kpis.get("total_underpayment_recoveries", 0) * 2, 30)
health_score -= min(global_kpis.get("total_issues_fixed", 0) * 0.5, 20)

health_score = max(5, min(health_score, 100))

st.metric("Enterprise Health Score", f"{health_score}/100")

if health_score >= 85:
    st.success("Enterprise automation health is excellent.")
elif health_score >= 60:
    st.warning("Enterprise automation health is moderate — review orchestrator logs.")
else:
    st.error("Enterprise automation health is degraded — investigate issues.")

st.markdown("---")

# ============================================================
# ENTERPRISE RISK PANEL
# ============================================================

st.subheader("⚠️ Enterprise Automation Risk")

risk_score = 100

risk_score -= min(global_kpis.get("total_denial_resolutions", 0) * 2, 30)
risk_score -= min(global_kpis.get("total_underpayment_recoveries", 0) * 2, 30)
risk_score -= min(global_kpis.get("total_issues_fixed", 0) * 0.5, 20)

risk_score = max(5, min(risk_score, 100))

st.metric("Enterprise Risk Score", f"{risk_score}/100")

if risk_score >= 85:
    st.success("Enterprise automation risk is low.")
elif risk_score >= 60:
    st.warning("Enterprise automation risk is moderate.")
else:
    st.error("Enterprise automation risk is high — review orchestrator logs.")

st.markdown("---")

# ============================================================
# ENTERPRISE LOGS PANEL
# ============================================================

st.subheader("📜 Enterprise Automation Logs")

for log in global_logs:
    with st.expander(f"Run at {log['timestamp']}"):
        st.write(f"Clinic: {log['clinic_id']}")
        st.write(f"Claims Processed: {log['claims_processed']}")

st.markdown("---")

# ============================================================
# CLINIC DEEP DIVE PANEL
# ============================================================

st.subheader("🏥 Clinic Deep Dive")

clinic_id = st.text_input("Clinic ID", "clinic_001")

if clinic_id:
    clinic_state = get_clinic_state(clinic_id)

    if clinic_state.get("status") == "success":
        st.write("### Clinic State")
        st.json(clinic_state["clinic"])

        st.write("### Clinic History")
        st.json(clinic_state["clinic"].get("history", {}))
    else:
        st.info("Clinic not registered or no data available.")

st.markdown("---")

# ============================================================
# ENTERPRISE INSIGHTS PANEL
# ============================================================

st.subheader("💡 Enterprise Automation Insights")

insights = []

if health_score < 70:
    insights.append("Automation health is declining — review pipelines and schedulers.")

if risk_score < 70:
    insights.append("Automation risk increasing — investigate denial and underpayment patterns.")

if total_issues_fixed > 200:
    insights.append("High volume of issues fixed — consider expanding auto-fix rules.")

if total_submissions > 300:
    insights.append("High submission volume — automation coverage is strong.")

if total_clinics > 50:
    insights.append("Large enterprise footprint — consider regional orchestrators.")

if not insights:
    st.success("No major enterprise-level concerns detected.")
else:
    for insight in insights:
        st.write(f"- {insight}")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
