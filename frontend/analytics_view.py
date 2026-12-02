import streamlit as st
import requests
import pandas as pd
import altair as alt

API_URL = "http://localhost:8000/api/analytics"


def show_analytics_view():
    st.title("Claim Analytics Dashboard")

    with st.spinner("Loading analytics..."):
        resp = requests.get(API_URL)

    if resp.status_code != 200:
        st.error("Backend error.")
        return

    data = resp.json()

    if "error" in data:
        st.error(data["error"])
        return

    # -----------------------------
    # Risk Level Distribution
    # -----------------------------
    st.subheader("Denial Risk Distribution")

    risk_df = pd.DataFrame({
        "Risk Level": list(data["risk_levels"].keys()),
        "Count": list(data["risk_levels"].values())
    })

    chart = alt.Chart(risk_df).mark_bar().encode(
        x="Risk Level",
        y="Count",
        color="Risk Level"
    )
    st.altair_chart(chart, use_container_width=True)

    # -----------------------------
    # Underpayment Summary
    # -----------------------------
    st.subheader("Underpayment Summary")

    st.metric(
        label="Underpaid Claims",
        value=data["underpaid_count"],
        delta=f"{data['underpaid_count']} out of {data['total_claims']}"
    )

    # -----------------------------
    # Procedure Frequency
    # -----------------------------
    st.subheader("Procedure Frequency")

    proc_df = pd.DataFrame({
        "Procedure": list(data["procedures"].keys()),
        "Count": list(data["procedures"].values())
    })

    proc_chart = alt.Chart(proc_df).mark_bar().encode(
        x="Procedure",
        y="Count",
        color="Procedure"
    )
    st.altair_chart(proc_chart, use_container_width=True)

    # -----------------------------
    # Insurer Distribution
    # -----------------------------
    st.subheader("Insurer Distribution")

    ins_df = pd.DataFrame({
        "Insurer": list(data["insurers"].keys()),
        "Count": list(data["insurers"].values())
    })

    ins_chart = alt.Chart(ins_df).mark_bar().encode(
        x="Insurer",
        y="Count",
        color="Insurer"
    )
    st.altair_chart(ins_chart, use_container_width=True)
