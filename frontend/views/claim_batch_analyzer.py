import streamlit as st
import pandas as pd
from api import analyze_claim_batch

def render():
    st.title("📦 Claim Batch Analyzer")

    st.write("Analyze all claims in the system for trends, issues, payer behavior, and financial performance.")

    with st.spinner("Running batch analysis..."):
        data = analyze_claim_batch()

    if "error" in data:
        st.error(data["error"])
        return

    # -------------------------
    # Summary
    # -------------------------
    st.subheader("Batch Summary")
    st.json(data.get("summary", {}))

    # -------------------------
    # Payer Breakdown
    # -------------------------
    st.subheader("Payer Breakdown")

    payer_df = pd.DataFrame(data.get("payer_breakdown", []))
    st.dataframe(payer_df, use_container_width=True)

    # -------------------------
    # Denial Trends
    # -------------------------
    st.subheader("Denial Trends")

    denial_df = pd.DataFrame(data.get("denial_trends", []))
    st.dataframe(denial_df, use_container_width=True)

    # -------------------------
    # Underpayment Trends
    # -------------------------
    st.subheader("Underpayment Trends")

    under_df = pd.DataFrame(data.get("underpayment_trends", []))
    st.dataframe(under_df, use_container_width=True)

    # -------------------------
    # High-Risk Claims
    # -------------------------
    st.subheader("High-Risk Claims")

    high_risk = pd.DataFrame(data.get("high_risk_claims", []))
    st.dataframe(high_risk, use_container_width=True)
