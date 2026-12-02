import streamlit as st
import requests

TOWER_API = "http://localhost:8000/ai-controltower"
ORCH_API = "http://localhost:8000/ai-orchestrator"


# ============================================================
# API HELPERS
# ============================================================

def get_tower_state():
    try:
        response = requests.get(f"{TOWER_API}/state")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_alerts():
    try:
        response = requests.get(f"{TOWER_API}/alerts")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_anomalies():
    try:
        response = requests.get(f"{TOWER_API}/anomalies")
        return response.json()
    except Exception:
        return {"status": "error"}

def run_tower(clinic_id: str):
    try:
        response = requests.post(f"{TOWER_API}/run/{clinic_id}")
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

st.title("🗼 AI Autonomous Global Control Tower")
st.caption("Global routing, load balancing, failover, anomaly detection, and safety governance.")

st.markdown("---")

# ============================================================
# GLOBAL CONTROL TOWER STATE
# ============================================================

st.subheader("🌍 Global Control Tower State")

tower_state = get_tower_state()

if tower_state.get("status") == "success":
    st.json(tower_state["state"])
else:
    st.error("Unable to load control tower state.")

st.markdown("---")

# ============================================================
# RUN CONTROL TOWER
# ============================================================

st.subheader("🚀 Run Control Tower for Clinic")

clinic_id = st.text_input("Clinic ID", "clinic_001")

if st.button("Run Control Tower"):
    result = run_tower(clinic_id)

    if result.get("status") == "success":
        st.success("Control Tower executed.")
        st.json(result)
    else:
        st.error("Control Tower run failed.")

st.markdown("---")

# ============================================================
# GLOBAL ALERTS
# ============================================================

st.subheader("📢 Global Alerts")

alerts_data = get_alerts()

if alerts_data.get("status") == "success":
    for alert in alerts_data["alerts"]:
        with st.expander(f"Alert at {alert['timestamp']}"):
            st.write(f"Clinic: {alert['clinic_id']}")
            st.write("Anomalies:")
            st.json(alert["anomalies"])
else:
    st.error("Unable to load alerts.")

st.markdown("---")

# ============================================================
# GLOBAL ANOMALIES
# ============================================================

st.subheader("⚠️ Global Anomalies")

anomaly_data = get_anomalies()

if anomaly_data.get("status") == "success":
    st.json(anomaly_data["anomalies"])
else:
    st.error("Unable to load anomalies.")

st.markmarkdown("---")

# ============================================================
# CLINIC DEEP DIVE
# ============================================================

st.subheader("🏥 Clinic Deep Dive")

if clinic_id:
    clinic_state = get_clinic_state(clinic_id)

    if clinic_state.get("status") == "success":
        st.json(clinic_state["clinic"])
    else:
        st.info("Clinic not registered or no data available.")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
