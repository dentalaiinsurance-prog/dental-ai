import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def generate_codes(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/coding/{patient_id}/generate", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_code_explanations(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/coding/{patient_id}/explanations", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_missing_codes(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/coding/{patient_id}/missing", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_risk_analysis(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/coding/{patient_id}/risk", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def cdt_coding_ai_page(token):
    st.title("🤖 Automated CDT Coding AI")

    patient_id = st.text_input("Enter Patient ID")

    if not patient_id:
        return

    if st.button("Generate CDT Codes"):
        with st.spinner("AI is analyzing clinical data..."):
            codes = generate_codes(patient_id, token)
            explanations = get_code_explanations(patient_id, token)
            missing = get_missing_codes(patient_id, token)
            risk = get_risk_analysis(patient_id, token)

        if codes is None:
            st.error("Failed to generate CDT codes.")
            return

        # -------------------------
        # Generated CDT Codes
        # -------------------------
        st.subheader("Generated CDT Codes")

        df_codes = pd.DataFrame(codes)
        st.dataframe(df_codes, use_container_width=True)

        st.write("---")

        # -------------------------
        # Code Explanations
        # -------------------------
        st.subheader("AI Explanations")

        df_expl = pd.DataFrame(explanations)
        st.dataframe(df_expl, use_container_width=True)

        st.write("---")

        # -------------------------
        # Missing Codes
        # -------------------------
        st.subheader("Missing or Suggested Codes")

        if missing:
            df_missing = pd.DataFrame(missing)
            st.dataframe(df_missing, use_container_width=True)
        else:
            st.info("No missing codes detected.")

        st.write("---")

        # -------------------------
        # Risk Analysis
        # -------------------------
        st.subheader("Coding Risk Analysis")

        if risk:
            df_risk = pd.DataFrame(risk)
            st.dataframe(df_risk, use_container_width=True)
        else:
            st.info("No coding risks detected.")

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
