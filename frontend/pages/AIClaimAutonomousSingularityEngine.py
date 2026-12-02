import streamlit as st
import requests

SING_API = "http://localhost:8000/ai-singularity"


# ============================================================
# API HELPERS
# ============================================================

def run_singularity():
    try:
        response = requests.post(f"{SING_API}/run")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_state():
    try:
        response = requests.get(f"{SING_API}/state")
        return response.json()
    except Exception:
        return {"status": "error"}


# ============================================================
# PAGE UI
# ============================================================

st.title("♾️ AI Autonomous Singularity Engine")
st.caption("Unified global super-intelligence governing the entire autonomous RCM ecosystem.")

st.markdown("---")

# ============================================================
# RUN SINGULARITY ENGINE
# ============================================================

st.subheader("🚀 Run Singularity Engine")

if st.button("Run Singularity"):
    result = run_singularity()

    if result.get("status") == "success":
        st.success("Singularity Engine executed.")
        st.json(result)
    else:
        st.error("Singularity Engine run failed.")

st.markdown("---")

# ============================================================
# SINGULARITY STATE
# ============================================================

st.subheader("🌐 Singularity State")

state_data = get_state()

if state_data.get("status") == "success":
    st.json(state_data["state"])
else:
    st.error("Unable to load Singularity state.")

st.markdown("---")

# ============================================================
# UNIFIED INTELLIGENCE PANEL
# ============================================================

st.subheader("🧠 Unified Intelligence")

if state_data.get("status") == "success":
    unified = state_data["state"].get("unified_intelligence", {})
    st.json(unified)
else:
    st.info("Unified intelligence not available.")

st.markdown("---")

# ============================================================
# GLOBAL OPTIMIZATIONS PANEL
# ============================================================

st.subheader("🔧 Global Optimizations")

if state_data.get("status") == "success":
    optimizations = state_data["state"].get("global_optimizations", {})
    st.json(optimizations)
else:
    st.info("No optimizations available.")

st.markdown("---")

# ============================================================
# GLOBAL ACTIONS PANEL
# ============================================================

st.subheader("⚡ Global Actions")

if state_data.get("status") == "success":
    actions = state_data["state"].get("global_actions", [])
    st.json(actions)
else:
    st.info("No actions available.")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
