import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def search_claims(query, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/claims/search", json=query, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# RESULT TABLE
# -------------------------
def results_table(results):
    st.subheader("Search Results")

    if not results:
        st.info("No claims found.")
        return

    for claim in results:
        claim_id = claim.get("id", "")
        patient = claim.get("patient_name", "")
        payer = claim.get("payer_name", "")
        dos = claim.get("date_of_service", "")
        status = claim.get("status", "")

        with st.expander(f"{patient} — {payer} — {dos} — {status}"):
            st.write(f"**Claim ID:** {claim_id}")
            st.write(f"**Patient:** {patient}")
            st.write(f"**Payer:** {payer}")
            st.write(f"**Date of Service:** {dos}")
            st.write(f"**Status:** {status}")

            if st.button(f"Open Claim {claim_id}", key=f"open_{claim_id}"):
                st.session_state["claim"] = claim
                st.session_state["page"] = "Claim Overview"
                st.rerun()

# -------------------------
# MAIN PAGE
# -------------------------
def claim_search_page(token):
    st.title("🔍 Claim Search")

    st.subheader("Search Filters")

    patient_name = st.text_input("Patient Name")
    payer_name = st.text_input("Payer Name")
    claim_number = st.text_input("Claim Number")
    status = st.selectbox("Status", ["", "Paid", "Denied", "Pending", "Processing"])
    dos = st.date_input("Date of Service", value=None)

    query = {}

    if patient_name:
        query["patient_name"] = patient_name

    if payer_name:
        query["payer_name"] = payer_name

    if claim_number:
        query["claim_number"] = claim_number

    if status:
        query["status"] = status

    if dos:
        query["date_of_service"] = str(dos)

    if st.button("Search"):
        results = search_claims(query, token)
        if results is None:
            st.error("Search failed.")
        else:
            results_table(results)

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
