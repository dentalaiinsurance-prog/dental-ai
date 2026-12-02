import streamlit as st
import pandas as pd
from api import get_case_acceptance_dashboard

def render():
    st.title("📈 Case Acceptance Dashboard")

    with st.spinner("Loading case acceptance analytics..."):
        data = get_case_acceptance_dashboard()

    if "error" in data:
        st.error(data["error"])
        return

    st.subheader("Overall Summary")
    st.json(data.get("summary", {}))

    st.subheader("Provider Acceptance Rates")
    provider_df = pd.DataFrame(data.get("provider_breakdown", []))
    st.dataframe(provider_df, use_container_width=True)

    st.subheader("Office Acceptance Rates")
    office_df = pd.DataFrame(data.get("office_breakdown", []))
    st.dataframe(office_df, use_container_width=True)

    st.subheader("Top Declined Cases")
    declined_df = pd.DataFrame(data.get("declined_cases", []))
    st.dataframe(declined_df, use_container_width=True)
