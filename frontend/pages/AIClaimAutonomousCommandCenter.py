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

st.title("🧠 AI Autonomous Command Center")
st.caption("Executive-level control panel for the entire autonomous RCM automation ecosystem.")

st.markdown("---")

# ============================================================
# GLOBAL STATE
# ============================================================

st.subheader("🌐 Global Autonomous State")

state_data = get_state()

if state_data.get("status") == "success":
    state = state_data["state"]

    st.write("### Registered Clinics")
    st.json(state.get("clinics", {}))

    st.write("### Global Logs")
    st.json(state.get("global_logs", []))

    st.write("### Global KPIs")
    st.json(state.get("global_kpis", {}))
else:
    st.error("Unable to load global state.")

st.markdown("---")

# ============================================================
# GLOBAL KPIs PANEL
# ============================================================

st.subheader("📊 Global Automation KPIs")

kpis_data = get_kpis()

if kpis_data.get("status") == "success":
    kpis = kpis_data["kpis"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Claims Processed", kpis["total_claims_processed"])
    col2.metric("Issues Fixed", kpis["total_issues_fixed"])
    col3.metric("Submissions", kpis["total_submissions"])

    col4, col5, col6 = st.columns(3)
    col4.metric("Appeals", kpis["total_appeals"])
    col5.metric("Underpayment Recoveries", kpis["total_underpayment_recoveries"])
    col6.metric("Denial Resolutions", kpis["total_denial_resolutions"])
else:
    st.error("Unable to load KPIs.")

st.markdown("---")

# ============================================================
# GLOBAL LOGS PANEL
# ============================================================

st.subheader("📜 Global Automation Logs")

logs_data = get_logs()

if logs_data.get("status") == "success":
    logs = logs_data["logs"]

    for log in logs:
        with st.expander(f"Run at {log['timestamp']}"):
            st.write(f"Clinic: {log['clinic_id']}")
            st.write(f"Claims Processed: {log['claims_processed']}")
else:
    st.error("Unable to load logs.")

st.markdown("---")

# ============================================================
# CLINIC INSIGHT PANEL
# ============================================================

st.subheader("🏥 Clinic Autonomous Insight")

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
# GLOBAL HEALTH PANEL
# ============================================================

st.subheader("❤️ Automation Health")

if state_data.get("status") == "success":
    kpis = state_data["state"]["global_kpis"]

    health_score = 100

    # Simple heuristic
    if kpis["total_denial_resolutions"] > 20:
        health_score -= 20
    if kpis["total_underpayment_recoveries"] > 20:
        health_score -= 20
    if kpis["total_issues_fixed"] > 100:
        health_score -= 10

    health_score = max(5, min(health_score, 100))

    st.metric("Automation Health Score", f"{health_score}/100")

    if health_score >= 85:
        st.success("Automation health is excellent.")
    elif health_score >= 60:
        st.warning("Automation health is moderate — review pipelines.")
    else:
        st.error("Automation health is degraded — investigate issues.")
else:
    st.error("Unable to compute automation health.")

st.markdown("---")

# ============================================================
# GLOBAL COVERAGE PANEL
# ============================================================

st.subheader("🛰️ Automation Coverage")

if state_data.get("status") == "success":
    clinics = state_data["state"]["clinics"]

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
else:
    st.error("Unable to load coverage.")

st.markdown("---")

# ============================================================
# GLOBAL RISK PANEL
# ============================================================

st.subheader("⚠️ Automation Risk")

if state_data.get("status") == "success":
    kpis = state_data["state"]["global_kpis"]

    risk_score = 100

    # Simple heuristic
    risk_score -= min(kpis["total_denial_resolutions"] * 2, 30)
    risk_score -= min(kpis["total_underpayment_recoveries"] * 2, 30)
    risk_score -= min(kpis["total_issues_fixed"] * 0.5, 20)

    risk_score = max(5, min(risk_score, 100))

    st.metric("Automation Risk Score", f"{risk_score}/100")

    if risk_score >= 85:
        st.success("Automation risk is low.")
    elif risk_score >= 60:
        st.warning("Automation risk is moderate.")
    else:
        st.error("Automation risk is high — review orchestrator logs.")
else:
    st.error("Unable to compute risk.")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
