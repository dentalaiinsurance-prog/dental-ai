import streamlit as st
import pandas as pd
from api import get_ar_dashboard

def render():
    st.title("💰 Accounts Receivable Dashboard")

    with st.spinner("Loading AR analytics..."):
        data = get_ar_dashboard()

    if "error" in data:
        st.error(data["error"])
        return

    st.subheader("AR Summary")
    st.json(data.get("summary", {}))

    st.subheader("Aging Buckets")
    aging_df = pd.DataFrame(data.get("aging", []))
    st.dataframe(aging_df, use_container_width=True)

    st.subheader("Provider Breakdown")
    provider_df = pd.DataFrame(data.get("provider_breakdown", []))
    st.dataframe(provider_df, use_container_width=True)

    st.subheader("Payer Breakdown")
    payer_df = pd.DataFrame(data.get("payer_breakdown", []))
    st.dataframe(payer_df, use_container_width=True)

    st.subheader("Top Outstanding Patients")
    top_df = pd.DataFrame(data.get("top_patients", []))
    st.dataframe(top_df, use_container_width=True)
