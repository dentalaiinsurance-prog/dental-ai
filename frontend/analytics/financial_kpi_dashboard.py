import streamlit as st
import requests
import pandas as pd
import altair as alt

API_BASE = "http://localhost:8000"


def get_financial_summary(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/financial/summary", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_revenue_timeline(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/financial/timeline", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_payer_mix(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/financial/payer_mix", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_underpayment_impact(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/financial/underpayment_impact", headers=headers)
    return r.json() if r.status_code == 200 else None


def financial_kpi_dashboard_page(token):
    st.title("💵 Financial KPI Dashboard")

    # -------------------------
    # Summary Metrics
    # -------------------------
    st.subheader("Summary Metrics")

    summary = get_financial_summary(token)
    if summary is None:
        st.error("Unable to load financial summary.")
        return

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Charges", f"${summary['total_charges']}")
    col2.metric("Total Payments", f"${summary['total_payments']}")
    col3.metric("Total Adjustments", f"${summary['total_adjustments']}")

    col4, col5, col6 = st.columns(3)
    col4.metric("Net Collections", f"${summary['net_collections']}")
    col5.metric("Collection Rate", f"{summary['collection_rate']}%")
    col6.metric("Underpayment Loss", f"${summary['underpayment_loss']}")

    st.write("---")

    # -------------------------
    # Revenue Trend Over Time
    # -------------------------
    st.subheader("📈 Revenue Trend Over Time")

    timeline = get_revenue_timeline(token)
    if timeline:
        df = pd.DataFrame(timeline)
        chart = (
            alt.Chart(df)
            .mark_line(point=True, color="#5cb85c")
            .encode(
                x="date:T",
                y="payments:Q",
                tooltip=["date:T", "payments:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No revenue timeline available.")

    st.write("---")

    # -------------------------
    # Payer Mix
    # -------------------------
    st.subheader("🏦 Payer Mix")

    payer_mix = get_payer_mix(token)
    if payer_mix:
        df_mix = pd.DataFrame(payer_mix)
        chart = (
            alt.Chart(df_mix)
            .mark_arc()
            .encode(
                theta="percentage:Q",
                color="payer_name:N",
                tooltip=["payer_name:N", "percentage:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No payer mix data available.")

    st.write("---")

    # -------------------------
    # Underpayment Impact
    # -------------------------
    st.subheader("⚠️ Underpayment Impact")

    impact = get_underpayment_impact(token)
    if impact:
        df_impact = pd.DataFrame(impact)
        chart = (
            alt.Chart(df_impact)
            .mark_bar(color="#d9534f")
            .encode(
                x="category:N",
                y="amount:Q",
                tooltip=["category:N", "amount:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No underpayment impact data available.")
