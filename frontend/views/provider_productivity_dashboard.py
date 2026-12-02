import streamlit as st
import pandas as pd
from api import get_provider_productivity

def render():
    st.title("👨‍⚕️ Provider Productivity Dashboard")

    st.write("Analyze production, collections, denial rates, underpayments, and performance trends for each provider.")

    with st.spinner("Loading provider productivity..."):
        data = get_provider_productivity()

    if "error" in data:
        st.error(data["error"])
        return

    providers = data.get("providers", [])
    summary = data.get("summary", {})

    # -------------------------
    # Summary Section
    # -------------------------
    st.subheader("Overall Summary")
    st.json(summary)

    # -------------------------
    # Provider Table
    # -------------------------
    st.subheader("Provider Metrics")

    if providers:
        df = pd.DataFrame(providers)
        st.dataframe(df, use_container_width=True)

        provider_names = [p.get("provider_name", "") for p in providers]
        selected = st.selectbox("Select Provider for Detailed View", provider_names)

        if selected:
            selected_data = next((p for p in providers if p.get("provider_name") == selected), None)
            if selected_data:
                st.subheader(f"{selected} — Detailed Metrics")
                st.json(selected_data)
    else:
        st.info("No provider productivity data available.")
