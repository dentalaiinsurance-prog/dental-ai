import streamlit as st
import requests
import pandas as pd
import altair as alt

API_BASE = "http://localhost:8000"


def get_staff_summary(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/staff/summary", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_staff_timeline(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/staff/timeline", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_staff_user_metrics(user_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/staff/by_user/{user_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def staff_productivity_analytics_page(token):
    st.title("📈 Staff Productivity Analytics")

    # -------------------------
    # Summary Table
    # -------------------------
    st.subheader("Team Productivity Summary")

    summary = get_staff_summary(token)
    if summary is None:
        st.error("Unable to load staff summary.")
        return

    df = pd.DataFrame(summary)
    st.dataframe(df, use_container_width=True)

    st.write("---")

    # -------------------------
    # Productivity Trend Over Time
    # -------------------------
    st.subheader("📅 Productivity Trend Over Time")

    timeline = get_staff_timeline(token)
    if timeline:
        df_timeline = pd.DataFrame(timeline)
        chart = (
            alt.Chart(df_timeline)
            .mark_line(point=True, color="#0275d8")
            .encode(
                x="date:T",
                y="actions:Q",
                tooltip=["date:T", "actions:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No timeline data available.")

    st.write("---")

    # -------------------------
    # Individual Staff Metrics
    # -------------------------
    st.subheader("👤 Individual Staff Metrics")

    user_ids = [u["user_id"] for u in summary]
    selected_user = st.selectbox("Select Staff Member", user_ids)

    if selected_user:
        metrics = get_staff_user_metrics(selected_user, token)
        if metrics is None:
            st.error("Unable to load user metrics.")
            return

        st.write(f"### {metrics['name']} — Detailed Metrics")

        col1, col2, col3 = st.columns(3)
        col1.metric("Claims Processed", metrics["claims_processed"])
        col2.metric("Follow‑Ups Completed", metrics["followups_completed"])
        col3.metric("Appeals Submitted", metrics["appeals_submitted"])

        col4, col5, col6 = st.columns(3)
        col4.metric("Payments Posted", metrics["payments_posted"])
        col5.metric("Rebills Submitted", metrics["rebills_submitted"])
        col6.metric("Automation Usage", f"{metrics['automation_usage']}%")

        st.write("---")

        # Productivity trend for selected user
        if "timeline" in metrics:
            df_user_timeline = pd.DataFrame(metrics["timeline"])
            chart = (
                alt.Chart(df_user_timeline)
                .mark_line(point=True, color="#5cb85c")
                .encode(
                    x="date:T",
                    y="actions:Q",
                    tooltip=["date:T", "actions:Q"]
                )
            )
            st.altair_chart(chart, use_container_width=True)
        else:
            st.info("No individual timeline available.")
