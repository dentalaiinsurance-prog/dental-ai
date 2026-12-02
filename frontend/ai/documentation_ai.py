import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def generate_documentation(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/documentation/{patient_id}/generate", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_sections(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/documentation/{patient_id}/sections", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_recommendations(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/documentation/{patient_id}/recommendations", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def documentation_ai_page(token):
    st.title("📝 Automated Documentation AI")

    patient_id = st.text_input("Enter Patient ID")

    if not patient_id:
        return

    if st.button("Generate Documentation"):
        with st.spinner("AI is generating clinical documentation..."):
            doc = generate_documentation(patient_id, token)
            sections = get_sections(patient_id, token)
            recs = get_recommendations(patient_id, token)

        if doc is None:
            st.error("Failed to generate documentation.")
            return

        # -------------------------
        # Full Documentation
        # -------------------------
        st.subheader("Generated Documentation")

        st.text_area("Documentation", value=doc.get("full_documentation", ""), height=300)

        st.write("---")

        # -------------------------
        # Documentation Sections
        # -------------------------
        st.subheader("Documentation Sections")

        df_sections = pd.DataFrame(sections)
        st.dataframe(df_sections, use_container_width=True)

        st.write("---")

        # -------------------------
        # AI Recommendations
        # -------------------------
        st.subheader("AI Recommendations")

        if recs:
            for r in recs:
                st.write(f"• {r}")
        else:
            st.info("No recommendations available.")

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
