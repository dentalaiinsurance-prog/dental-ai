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

st.title("🌍 AI Autonomous Global Dashboard")
st.caption("Global automation intelligence across enterprises, countries, regions, and clinic networks.")

st.markdown("---")

# ============================================================
# LOAD GLOBAL STATE
# ============================================================

state_data = get_state()

if state_data.get("status") != "success":
    st.error("Unable to load global automation state.")
    st.stop()

state = state_data["state"]
clinics = state.get("clinics", {})
global_kpis = state.get("global_kpis", {})
global_logs = state.get("global_logs", [])

# ============================================================
# GLOBAL SUMMARY PANEL
# ============================================================

st.subheader("📊 Global Automation Summary")

total_clinics = len(clinics)
total_claims = global_kpis.get("total_claims_processed", 0)
total_submissions = global_kpis.get("total_submissions", 0)
total_issues_fixed = global_kpis.get("total_issues_fixed", 0)
total_appeals = global_kpis.get("total_appeals", 0)
total_underpayments = global_kpis.get("total_underpayment_recoveries", 0)
total_denials = global_kpis.get("total_denial_resolutions", 0)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Global Clinics", total_clinics)
col2.metric("Claims Processed", total_claims)
col3.metric("Issues Fixed", total_issues_fixed)
col4.metric("Submissions", total_submissions)

col5, col6, col7 = st.columns(3)
col5.metric("Appeals", total_appeals)
col6.metric("Underpayment Recoveries", total_underpayments)
col7.metric("Denial Resolutions", total_denials)

st.markdown("---")

# ============================================================
# GLOBAL COVERAGE PANEL
# ============================================================

st.subheader("🛰️ Global Automation Coverage")

coverage_rows = []

for cid, data in clinics.items():
    claims = data.get("claims", {})
    history = data.get("history", {})

    coverage_rows.append({
        "Clinic": cid,
        "Claims Registered", len(claims),
        "Runs Completed": len(history)
    })

st.dataframe(coverage_rows)

st.markdown("---")

# ============================================================
# GLOBAL HEALTH PANEL
# ============================================================

st.subheader("❤️ Global Automation Health")

health_score = 100

health_score -= min(total_denials * 2, 30)
health_score -= min(total_underpayments * 2, 30)
health_score -= min(total_issues_fixed * 0.5, 20)

health_score = max(5, min(health_score, 100))

st.metric("Global Health Score", f"{health_score}/100")

if health_score >= 85:
    st.success("Global automation health is excellent.")
elif health_score >= 60:
    st.warning("Global automation health is moderate — review regional orchestrators.")
else:
    st.error("Global automation health is degraded — investigate issues.")

st.markdown("---")

# ============================================================
# GLOBAL RISK PANEL
# ============================================================

st.subheader("⚠️ Global Automation Risk")

risk_score = 100

risk_score -= min(total_denials * 2, 30)
risk_score -= min(total_underpayments * 2, 30)
risk_score -= min(total_issues_fixed * 0.5, 20)

risk_score = max(5, min(risk_score, 100))

st.metric("Global Risk Score", f"{risk_score}/100")

if risk_score >= 85:
    st.success("Global automation risk is low.")
elif risk_score >= 60:
    st.warning("Global automation risk is moderate.")
else:
    st.error("Global automation risk is high — review global logs.")

st.markdown("---")

# ============================================================
# GLOBAL LOGS PANEL
# ============================================================

st.subheader("📜 Global Automation Logs")

for log in global_logs:
    with st.expander(f"Run at {log['timestamp']}"):
        st.write(f"Clinic: {log['clinic_id']}")
        st.write(f"Claims Processed: {log['claims_processed']}")

st.markdown("---")

# ============================================================
# GLOBAL CLINIC DEEP DIVE PANEL
# ============================================================

st.subheader("🏥 Global Clinic Deep Dive")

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
# GLOBAL INSIGHTS PANEL
# ============================================================

st.subheader("💡 Global Automation Insights")

insights = []

if health_score < 70:
    insights.append("Global automation health declining — review orchestrators and schedulers.")

if risk_score < 70:
    insights.append("Global automation risk increasing — investigate denial and underpayment patterns.")

if total_issues_fixed > 500:
    insights.append("High volume of issues fixed — expand auto-fix rules globally.")

if total_submissions > 1000:
    insights.append("High submission volume — automation coverage is strong worldwide.")

if total_clinics > 200:
    insights.append("Large global footprint — consider regional orchestrator clusters.")

if not insights:
    st.success("No major global concerns detected.")
else:
    for insight in insights:
        st.write(f"- {insight}")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
