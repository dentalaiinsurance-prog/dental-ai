import streamlit as st
import requests

BRAIN_API = "http://localhost:8000/ai-globalbrain"


# ============================================================
# API HELPERS
# ============================================================

def run_brain():
    try:
        response = requests.post(f"{BRAIN_API}/run")
        return response.json()
    except Exception:
        return {"status": "error"}

def get_state():
    try:
        response = requests.get(f"{BRAIN_API}/state")
        return response.json()
    except Exception:
        return {"status": "error"}


# ============================================================
# PAGE UI
# ============================================================

st.title("🧬 AI Autonomous Global Brain")
st.caption("Self-learning, self-optimizing intelligence layer for worldwide autonomous RCM.")

st.markdown("---")

# ============================================================
# RUN GLOBAL BRAIN
# ============================================================

st.subheader("🚀 Run Global Brain")

if st.button("Run Global Brain"):
    result = run_brain()

    if result.get("status") == "success":
        st.success("Global Brain executed.")
        st.json(result)
    else:
        st.error("Global Brain run failed.")

st.markdown("---")

# ============================================================
# GLOBAL BRAIN STATE
# ============================================================

st.subheader("🌍 Global Brain State")

state_data = get_state()

if state_data.get("status") == "success":
    st.json(state_data["state"])
else:
    st.error("Unable to load Global Brain state.")

st.markdown("---")

# ============================================================
# GLOBAL INSIGHTS
# ============================================================

st.subheader("💡 Global Insights")

if state_data.get("status") == "success":
    insights = state_data["state"].get("global_insights", [])
    for insight in insights:
        st.write(f"- {insight}")
else:
    st.info("No insights available.")

st.markdown("---")

# ============================================================
# GLOBAL IMPROVEMENTS
# ============================================================

st.subheader("🔧 Global Improvements")

if state_data.get("status") == "success":
    improvements = state_data["state"].get("improvements", {})
    st.json(improvements)
else:
    st.info("No improvements available.")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
