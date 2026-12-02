import streamlit as st
import requests

API_BASE = "http://localhost:8000/automation"


# ============================================================
# RUN AUTOMATION
# ============================================================

def run_automation(clinic_id: str, claim_id: str):
    try:
        response = requests.post(f"{API_BASE}/run/{clinic_id}/{claim_id}")
        return response.json().get("automation", {})
    except Exception:
        return {}


# ============================================================
# PAGE UI
# ============================================================

st.title("⚙️ Claim Automation Engine")
st.caption("Run full payer automation for any claim.")

clinic_id = st.text_input("Clinic ID", "clinic_001")
claim_id = st.text_input("Claim ID", "CLAIM-12345")

if st.button("Run Automation"):
    if not clinic_id or not claim_id:
        st.error("Please enter both Clinic ID and Claim ID.")
    else:
        result = run_automation(clinic_id, claim_id)

        if not result:
            st.error("Automation failed or API unavailable.")
        else:
            st.success("Automation completed")

            st.subheader("🔧 Automation Profile")
            st.write(result.get("automation_profile", {}))

            st.subheader("📊 Automation Results")

            for step in result.get("results", []):
                with st.expander(f"{step.get('step')}"):
                    st.write(step)
