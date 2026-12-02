import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def check_eligibility(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/eligibility/check", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def eligibility_checker_page(token):
    st.title("🩺 Eligibility & Benefits Checker")

    st.subheader("Patient Information")

    patient_name = st.text_input("Patient Name")
    dob = st.date_input("Date of Birth", value=None)
    subscriber_id = st.text_input("Subscriber ID")
    payer_name = st.text_input("Payer Name")

    st.subheader("Optional Details")

    group_number = st.text_input("Group Number")
    relationship = st.selectbox("Relationship to Subscriber", ["Self", "Spouse", "Child", "Other"])
    dos = st.date_input("Date of Service", value=None)

    if st.button("Check Eligibility"):
        if not patient_name or not dob or not subscriber_id or not payer_name:
            st.error("Please fill all required fields.")
            return

        payload = {
            "patient_name": patient_name,
            "dob": str(dob),
            "subscriber_id": subscriber_id,
            "payer_name": payer_name,
            "group_number": group_number,
            "relationship": relationship,
            "date_of_service": str(dos) if dos else None
        }

        with st.spinner("Checking eligibility..."):
            result = check_eligibility(payload, token)

        if result is None:
            st.error("Eligibility check failed.")
            return

        st.success("Eligibility Verified")

        st.subheader("Coverage Status")
        st.write(result.get("coverage_status", "Unknown"))

        st.subheader("Plan Details")
        plan = result.get("plan_details", {})
        st.write(f"**Plan Name:** {plan.get('plan_name', '')}")
        st.write(f"**Effective Date:** {plan.get('effective_date', '')}")
        st.write(f"**Termination Date:** {plan.get('termination_date', '')}")

        st.subheader("Benefits Summary")
        benefits = result.get("benefits", [])
        if benefits:
            df = pd.DataFrame(benefits)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No benefits returned.")

        st.subheader("Frequency Limitations")
        freq = result.get("frequency_limitations", [])
        for item in freq:
            with st.expander(item.get("cdt_code", "Unknown")):
                st.write(f"**Description:** {item.get('description', '')}")
                st.write(f"**Limit:** {item.get('limit', '')}")
                st.write(f"**Used:** {item.get('used', '')}")

        st.subheader("Payer Response")
        st.write(result.get("payer_response", "No response message."))

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
