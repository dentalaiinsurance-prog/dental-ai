import streamlit as st
import pandas as pd
from api import check_eligibility, bulk_eligibility, eligibility_history

def render():
    st.title("🛡️ Insurance Eligibility Verification Center")

    st.write("Check real-time eligibility, benefits, frequencies, waiting periods, and plan limitations.")

    st.subheader("Single Patient Eligibility Check")

    patient_id = st.text_input("Patient ID")
    subscriber_id = st.text_input("Subscriber ID")
    payer = st.text_input("Payer Name")

    if st.button("Check Eligibility"):
        if not patient_id or not subscriber_id or not payer:
            st.error("All fields required.")
            return

        payload = {
            "patient_id": patient_id,
            "subscriber_id": subscriber_id,
            "payer": payer
        }

        with st.spinner("Checking eligibility..."):
            result = check_eligibility(payload)

        if "error" in result:
            st.error(result["error"])
            return

        st.success("Eligibility retrieved!")

        st.subheader("Plan Summary")
        st.json(result.get("plan_summary", {}))

        st.subheader("Benefits Breakdown")
        benefits_df = pd.DataFrame(result.get("benefits", []))
        st.dataframe(benefits_df, use_container_width=True)

        st.subheader("Frequencies & Limitations")
        freq_df = pd.DataFrame(result.get("frequencies", []))
        st.dataframe(freq_df, use_container_width=True)

    st.write("---")

    st.subheader("Eligibility History")

    hist_id = st.text_input("Patient ID for History")

    if st.button("Load Eligibility History"):
        if not hist_id:
            st.error("Patient ID required.")
            return

        with st.spinner("Loading history..."):
            history = eligibility_history(hist_id)

        if "error" in history:
            st.error(history["error"])
            return

        df = pd.DataFrame(history.get("history", []))
        st.dataframe(df, use_container_width=True)

    st.write("---")

    st.subheader("Bulk Eligibility (Tomorrow’s Schedule)")

    if st.button("Run Bulk Eligibility"):
        with st.spinner("Checking all scheduled patients..."):
            result = bulk_eligibility()

        if "error" in result:
            st.error(result["error"])
            return

        st.success("Bulk eligibility completed!")

        df = pd.DataFrame(result.get("patients", []))
        st.dataframe(df, use_container_width=True)
