import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_preauths(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/preauth/{patient_id}/list", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def create_preauth(patient_id, payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/preauth/{patient_id}/create", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_preauth_details(preauth_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/preauth/details/{preauth_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def submit_preauth(preauth_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/preauth/submit/{preauth_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def pre_authorization_page(token):
    st.title("📝 Insurance Pre‑Authorization Module")

    patient_id = st.text_input("Enter Patient ID")

    if not patient_id:
        return

    if st.button("Load Pre‑Authorizations"):
        with st.spinner("Loading pre‑auths..."):
            preauths = get_preauths(patient_id, token)

        if preauths is None:
            st.error("Failed to load pre‑auths.")
            return

        st.subheader("Existing Pre‑Authorizations")

        df = pd.DataFrame(preauths)
        st.dataframe(df, use_container_width=True)

        selected_preauth = None

        for pa in preauths:
            with st.expander(f"Pre‑Auth {pa.get('id')} — {pa.get('status')}"):
                st.write(f"**Status:** {pa.get('status')}")
                st.write(f"**Created:** {pa.get('created_date')}")
                st.write(f"**Payer:** {pa.get('payer_name')}")
                st.write(f"**Procedures:** {', '.join(pa.get('cdt_codes', []))}")

                if st.button(f"View Details {pa.get('id')}", key=f"view_{pa.get('id')}"):
                    details = get_preauth_details(pa.get("id"), token)
                    if details:
                        st.write("### Pre‑Auth Details")
                        st.write(f"**Clinical Notes:** {details.get('clinical_notes')}")
                        st.write(f"**Images Attached:** {details.get('images')}")
                        st.write(f"**Perio Chart Included:** {details.get('perio_included')}")
                        st.write(f"**Treatment Plan:** {details.get('treatment_plan')}")

                        st.write("### Payer Response")
                        st.write(details.get("payer_response", "No response yet."))

                if st.button(f"Submit Pre‑Auth {pa.get('id')}", key=f"submit_{pa.get('id')}"):
                    result = submit_preauth(pa.get("id"), token)
                    if result is None:
                        st.error("Submission failed.")
                    else:
                        st.success("Pre‑Auth submitted!")
                        st.rerun()

        st.write("---")

        # -------------------------
        # Create New Pre‑Auth
        # -------------------------
        st.subheader("Create New Pre‑Authorization")

        payer_name = st.text_input("Payer Name")
        cdt_codes = st.text_input("CDT Codes (comma separated)")
        clinical_notes = st.text_area("Clinical Notes")
        include_images = st.checkbox("Include Clinical Images")
        include_perio = st.checkbox("Include Perio Chart")
        include_treatment_plan = st.checkbox("Include Treatment Plan")

        if st.button("Create Pre‑Auth"):
            payload = {
                "payer_name": payer_name,
                "cdt_codes": [c.strip() for c in cdt_codes.split(",")],
                "clinical_notes": clinical_notes,
                "include_images": include_images,
                "include_perio": include_perio,
                "include_treatment_plan": include_treatment_plan
            }

            with st.spinner("Creating pre‑auth..."):
                result = create_preauth(patient_id, payload, token)

            if result is None:
                st.error("Failed to create pre‑auth.")
            else:
                st.success("Pre‑Auth created!")
                st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
