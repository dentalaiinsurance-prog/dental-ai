import streamlit as st
import pandas as pd
from api import get_payer_performance

def render():
    st.title("📊 Payer Performance Dashboard")

    st.write("Analyze denial rates, turnaround time, underpayment frequency, and payer behavior trends.")

    with st.spinner("Loading payer performance..."):
        data = get_payer_performance()

    if "error" in data:
        st.error(data["error"])
        return

    payers = data.get("payers", [])
    summary = data.get("summary", {})

    # -------------------------
    # Summary Section
    # -------------------------
    st.subheader("Overall Summary")
    st.json(summary)

    # -------------------------
    # Payer Table
    # -------------------------
    st.subheader("Payer Metrics")

    if payers:
        df = pd.DataFrame(payers)
        st.dataframe(df, use_container_width=True)

        payer_names = [p.get("payer_name", "") for p in payers]
        selected = st.selectbox("Select Payer for Detailed View", payer_names)

        if selected:
            selected_data = next((p for p in payers if p.get("payer_name") == selected), None)
            if selected_data:
                st.subheader(f"{selected} — Detailed Metrics")
                st.json(selected_data)
    else:
        st.info("No payer performance data available.")
