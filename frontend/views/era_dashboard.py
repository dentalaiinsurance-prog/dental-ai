import streamlit as st
import pandas as pd
from api import ingest_era, get_era_dashboard

def render():
    st.title("💳 ERA Dashboard & Auto‑Posting")

    st.write("Upload 835 ERA files, auto‑post payments, and analyze payer + provider performance.")

    uploaded_files = st.file_uploader(
        "Upload ERA (835) files",
        type=["txt", "835"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.info(f"{len(uploaded_files)} ERA files selected.")

    if uploaded_files and st.button("Ingest ERA Files"):
        with st.spinner("Processing ERA files..."):
            result = ingest_era(uploaded_files)

        if "error" in result:
            st.error(result["error"])
            return

        st.success("ERA ingestion complete!")

        st.subheader("Ingested ERA Summary")
        st.json(result)

    st.write("---")

    st.subheader("ERA Dashboard")

    with st.spinner("Loading ERA analytics..."):
        dashboard = get_era_dashboard()

    if "error" in dashboard:
        st.error(dashboard["error"])
        return

    # -------------------------
    # Summary
    # -------------------------
    st.subheader("Overall Summary")
    st.json(dashboard.get("summary", {}))

    # -------------------------
    # Payments Table
    # -------------------------
    st.subheader("Payments")
    payments_df = pd.DataFrame(dashboard.get("payments", []))
    st.dataframe(payments_df, use_container_width=True)

    # -------------------------
    # Adjustments
    # -------------------------
    st.subheader("Adjustments")
    adj_df = pd.DataFrame(dashboard.get("adjustments", []))
    st.dataframe(adj_df, use_container_width=True)

    # -------------------------
    # Provider Breakdown
    # -------------------------
    st.subheader("Provider Breakdown")
    provider_df = pd.DataFrame(dashboard.get("provider_breakdown", []))
    st.dataframe(provider_df, use_container_width=True)

    # -------------------------
    # Payer Breakdown
    # -------------------------
    st.subheader("Payer Breakdown")
    payer_df = pd.DataFrame(dashboard.get("payer_breakdown", []))
    st.dataframe(payer_df, use_container_width=True)
