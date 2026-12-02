import streamlit as st
import pandas as pd
from api import get_claim_status, refresh_all_claim_statuses

def render():
    st.title("📡 Real-Time Claim Status Tracker")

    st.write("Check live claim statuses from payer APIs and auto-sync timelines.")

    claim_id = st.text_input("Enter Claim ID")

    if st.button("Check Status"):
        if not claim_id:
            st.error("Claim ID required.")
            return

        with st.spinner("Checking payer API..."):
            result = get_claim_status(claim_id)

        if "error" in result:
            st.error(result["error"])
            return

        st.success("Status retrieved!")

        st.subheader("Claim Status")
        st.json(result)

    st.write("---")

    st.subheader("Refresh All Claim Statuses")

    if st.button("Refresh All"):
        with st.spinner("Refreshing all claims..."):
            result = refresh_all_claim_statuses()

        if "error" in result:
            st.error(result["error"])
            return

        st.success("All claim statuses updated!")

        df = pd.DataFrame(result.get("claims", []))
        st.dataframe(df, use_container_width=True)
