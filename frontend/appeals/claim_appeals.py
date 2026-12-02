import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_appeals(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/appeals/{claim_id}/list", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def create_appeal(claim_id, payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/appeals/{claim_id}/create", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_appeal_details(appeal_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/appeals/details/{appeal_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def submit_appeal(appeal_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/appeals/submit/{appeal_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def claim_appeals_page(token):
    st.title("📨 Automated Claim Appeals")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    if st.button("Load Appeals"):
        with st.spinner("Loading appeals..."):
            appeals = get_appeals(claim_id, token)

        if appeals is None:
            st.error("Failed to load appeals.")
            return

        st.subheader("Existing Appeals")

        df = pd.DataFrame(appeals)
        st.dataframe(df, use_container_width=True)

        selected_appeal = None

        for ap in appeals:
            with st.expander(f"Appeal {ap.get('id')} — {ap.get('status')}"):
                st.write(f"**Status:** {ap.get('status')}")
                st.write(f"**Reason:** {ap.get('reason')}")
                st.write(f"**Created:** {ap.get('created_date')}")
                st.write(f"**Payer:** {ap.get('payer_name')}")

                if st.button(f"View Details {ap.get('id')}", key=f"view_{ap.get('id')}"):
                    details = get_appeal_details(ap.get("id"), token)
                    if details:
                        st.write("### Appeal Details")
                        st.write(f"**Appeal Letter:** {details.get('appeal_letter')}")
                        st.write(f"**Documentation Included:** {details.get('documentation')}")
                        st.write(f"**Images Included:** {details.get('images')}")
                        st.write(f"**Contracts Included:** {details.get('contracts')}")
                        st.write(f"**Rule Violations:** {details.get('rule_violations')}")

                        st.write("### Payer Response")
                        st.write(details.get("payer_response", "No response yet."))

                if st.button(f"Submit Appeal {ap.get('id')}", key=f"submit_{ap.get('id')}"):
                    result = submit_appeal(ap.get("id"), token)
                    if result is None:
                        st.error("Submission failed.")
                    else:
                        st.success("Appeal submitted!")
                        st.rerun()

        st.write("---")

        # -------------------------
        # Create New Appeal
        # -------------------------
        st.subheader("Create New Appeal")

        reason = st.text_input("Appeal Reason")
        clinical_notes = st.text_area("Clinical Notes")
        include_images = st.checkbox("Include Clinical Images")
        include_perio = st.checkbox("Include Perio Chart")
        include_treatment_plan = st.checkbox("Include Treatment Plan")
        include_contracts = st.checkbox("Include Payer Contract Excerpts")
        include_rule_violations = st.checkbox("Include Rule Violations")

        if st.button("Generate Appeal"):
            payload = {
                "reason": reason,
                "clinical_notes": clinical_notes,
                "include_images": include_images,
                "include_perio": include_perio,
                "include_treatment_plan": include_treatment_plan,
                "include_contracts": include_contracts,
                "include_rule_violations": include_rule_violations
            }

            with st.spinner("Generating appeal..."):
                result = create_appeal(claim_id, payload, token)

            if result is None:
                st.error("Failed to generate appeal.")
            else:
                st.success("Appeal generated!")
                st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
