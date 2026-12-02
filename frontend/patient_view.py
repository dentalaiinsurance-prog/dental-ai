import streamlit as st
import requests
import pandas as pd

API_URL = "http://localhost:8000/api/patient/"


def show_patient_view():
    st.title("Patient History Viewer")

    name = st.text_input("Enter patient name")

    if st.button("Load History"):
        if not name:
            st.error("Please enter a patient name.")
            return

        with st.spinner("Loading patient history..."):
            resp = requests.get(API_URL + name)

        if resp.status_code != 200:
            st.error("Backend error.")
            return

        data = resp.json()
        claims = data.get("claims", [])

        if not claims:
            st.info("No claims found for this patient.")
            return

        # Table
        df = pd.DataFrame([
            {
                "Claim ID": c["parsed"].get("claim_id"),
                "Procedure": c["parsed"].get("procedure_code"),
                "Allowed": c["parsed"].get("allowed_amount"),
                "Paid": c["parsed"].get("paid_amount"),
                "Underpaid": c["underpayment"]["is_underpaid"],
                "Risk Level": c["denial_prediction"]["risk_level"],
                "Risk Score": c["denial_prediction"]["risk_score"],
                "Date": c["parsed"].get("date_of_service"),
            }
            for c in claims
        ])

        st.subheader("Patient Claim History")
        st.dataframe(df, use_container_width=True)

        # Select claim
        st.subheader("Claim Details")
        selected_id = st.selectbox("Select Claim ID", df["Claim ID"].unique())

        selected_claim = next(c for c in claims if c["parsed"].get("claim_id") == selected_id)

        st.markdown("### Parsed EOB Data")
        st.json(selected_claim["parsed"])

        st.markdown("### Underpayment")
        st.json(selected_claim["underpayment"])

        st.markdown("### Denial Prediction")
        st.json(selected_claim["denial_prediction"])

        st.markdown("### Timeline")
        for event in selected_claim["timeline"]:
            st.markdown(f"- **{event['event']}** — {event['date']}  
                {event['details']}")
