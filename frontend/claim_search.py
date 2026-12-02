import streamlit as st
import requests
import pandas as pd

API_SEARCH_URL = "http://localhost:8000/api/search"


def show_claim_search():
    st.title("Claim Search")

    st.write("Search claims by patient, claim ID, procedure, risk level, or underpayment.")

    # Search input
    query = st.text_input("Search (patient, claim ID, procedure, etc.)")

    risk_filter = st.selectbox("Risk Level", ["Any", "LOW", "MEDIUM", "HIGH"])
    under_filter = st.selectbox("Underpayment", ["Any", "Yes", "No"])

    if st.button("Search"):
        params = {
            "query": query,
            "risk": risk_filter if risk_filter != "Any" else "",
            "underpaid": (
                "true" if under_filter == "Yes"
                else "false" if under_filter == "No"
                else ""
            )
        }

        with st.spinner("Searching..."):
            try:
                resp = requests.get(API_SEARCH_URL, params=params)
                if resp.status_code != 200:
                    st.error("Backend error.")
                    return
                results = resp.json().get("results", [])
            except Exception:
                st.error("Could not connect to backend.")
                return

        if not results:
            st.info("No matching claims found.")
            return

        # Convert to DataFrame
        df = pd.DataFrame([
            {
                "Claim ID": c["parsed"].get("claim_id"),
                "Patient": c["parsed"].get("patient"),
                "Procedure": c["parsed"].get("procedure_code"),
                "Allowed": c["parsed"].get("allowed_amount"),
                "Paid": c["parsed"].get("paid_amount"),
                "Underpaid": c["underpayment"]["is_underpaid"],
                "Risk Score": c["denial_prediction"]["risk_score"],
                "Risk Level": c["denial_prediction"]["risk_level"],
            }
            for c in results
        ])

        st.subheader("Search Results")
        st.dataframe(df, use_container_width=True)

        # Select a claim to view details
        st.subheader("Claim Details")
        selected_id = st.selectbox("Select Claim ID", df["Claim ID"].unique())

        selected_claim = next(c for c in results if c["parsed"].get("claim_id") == selected_id)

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
