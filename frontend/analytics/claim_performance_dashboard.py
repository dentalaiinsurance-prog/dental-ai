import streamlit as st
import requests
import pandas as pd
import altair as alt

API_BASE = "http://localhost:8000"


def get_claim_summary(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/claims/summary", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_claim_timeline(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/claims/timeline", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_status_breakdown(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/claims/status_breakdown", headers=headers)
    return r.json() if r.status_code == 200 else None


def claim_performance_dashboard_page(token):
    st.title("📊 Claim Performance Dashboard")

    # -------------------------
    # Summary Metrics
    # -------------------------
    st.subheader("Summary Metrics")

    summary = get_claim_summary(token)
    if summary is None:
        st.error("Unable to load summary data.")
        return

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Claims", summary["total_claims"])
    col2.metric("Paid Claims", summary["paid_claims"])
    col3.metric("Denied Claims", summary["denied_claims"])

    col4, col5, col6 = st.columns(3)
    col4.metric("Avg Processing Time (days)", summary["avg_processing_days"])
    col5.metric("Avg Payer Response (days)", summary["avg_payer_response_days"])
    col6.metric("Appeal Success Rate", f"{summary['appeal_success_rate']}%")

    st.write("---")

    # -------------------------
    # Claim Volume Over Time
    # -------------------------
    st.subheader("📈 Claim Volume Over Time")

    timeline = get_claim_timeline(token)
    if timeline:
        df = pd.DataFrame(timeline)
        chart = (
            alt.Chart(df)
            .mark_line(point=True)
            .encode(
                x="date:T",
                y="count:Q",
                tooltip=["date:T", "count:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No timeline data available.")

    st.write("---")

    # -------------------------
    # Status Breakdown
    # -------------------------
    st.subheader("📘 Claim Status Breakdown")

    breakdown = get_status_breakdown(token)
    if breakdown:
        df = pd.DataFrame(
            [{"status": k, "count": v} for k, v in breakdown.items()]
        )
        chart = (
            alt.Chart(df)
            .mark_bar()
            .encode(
                x="status:N",
                y="count:Q",
                color="status:N",
                tooltip=["status:N", "count:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No status breakdown available.")
