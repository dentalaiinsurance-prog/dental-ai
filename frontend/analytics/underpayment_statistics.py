import streamlit as st
import requests
import pandas as pd
import altair as alt

API_BASE = "http://localhost:8000"


def get_underpayment_summary(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/underpayments/summary", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_underpayment_timeline(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/underpayments/timeline", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_underpayment_by_payer(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/underpayments/by_payer", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_underpayment_by_code(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/underpayments/by_code", headers=headers)
    return r.json() if r.status_code == 200 else None


def underpayment_statistics_page(token):
    st.title("⚠️ Underpayment Statistics")

    # -------------------------
    # Summary Metrics
    # -------------------------
    st.subheader("Summary Metrics")

    summary = get_underpayment_summary(token)
    if summary is None:
        st.error("Unable to load underpayment summary.")
        return

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Underpayments", summary["total_underpayments"])
    col2.metric("Total Underpaid Amount", f"${summary['total_underpaid_amount']}")
    col3.metric("Avg Underpayment per Claim", f"${summary['avg_underpayment']}")

    st.write("---")

    # -------------------------
    # Underpayment Trend Over Time
    # -------------------------
    st.subheader("📈 Underpayment Trend Over Time")

    timeline = get_underpayment_timeline(token)
    if timeline:
        df = pd.DataFrame(timeline)
        chart = (
            alt.Chart(df)
            .mark_line(point=True, color="#d9534f")
            .encode(
                x="date:T",
                y="underpaid_amount:Q",
                tooltip=["date:T", "underpaid_amount:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No timeline data available.")

    st.write("---")

    # -------------------------
    # Underpayment by Payer
    # -------------------------
    st.subheader("🏦 Underpayment by Payer")

    payer_data = get_underpayment_by_payer(token)
    if payer_data:
        df_payer = pd.DataFrame(payer_data)
        chart = (
            alt.Chart(df_payer)
            .mark_bar(color="#5bc0de")
            .encode(
                x="payer_name:N",
                y="underpaid_amount:Q",
                tooltip=["payer_name:N", "underpaid_amount:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No payer underpayment data available.")

    st.write("---")

    # -------------------------
    # Underpayment by CDT Code
    # -------------------------
    st.subheader("🦷 Underpayment by CDT Code")

    code_data = get_underpayment_by_code(token)
    if code_data:
        df_code = pd.DataFrame(code_data)
        chart = (
            alt.Chart(df_code)
            .mark_bar(color="#f0ad4e")
            .encode(
                x="code:N",
                y="underpaid_amount:Q",
                tooltip=["code:N", "underpaid_amount:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No CDT code underpayment data available.")
