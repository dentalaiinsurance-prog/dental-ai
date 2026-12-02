import streamlit as st
import requests
import pandas as pd
import altair as alt

API_BASE = "http://localhost:8000"


def get_automation_summary(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/automation/summary", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_automation_timeline(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/automation/timeline", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_automation_by_module(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/automation/by_module", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_automation_by_payer(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/automation/by_payer", headers=headers)
    return r.json() if r.status_code == 200 else None


def automation_performance_page(token):
    st.title("🤖 Automation Performance Metrics")

    # -------------------------
    # Summary Metrics
    # -------------------------
    st.subheader("Summary Metrics")

    summary = get_automation_summary(token)
    if summary is None:
        st.error("Unable to load automation summary.")
        return

    col1, col2, col3 = st.columns(3)
    col1.metric("Automation Success Rate", f"{summary['success_rate']}%")
    col2.metric("Automation Failure Rate", f"{summary['failure_rate']}%")
    col3.metric("Avg Time Saved per Claim", f"{summary['avg_time_saved_minutes']} min")

    col4, col5, col6 = st.columns(3)
    col4.metric("Total Hours Saved", f"{summary['total_hours_saved']}")
    col5.metric("Modules Automated", summary["modules_automated"])
    col6.metric("Automation Impact on Underpayments", f"{summary['underpayment_reduction']}%")

    st.write("---")

    # -------------------------
    # Automation Trend Over Time
    # -------------------------
    st.subheader("📈 Automation Trend Over Time")

    timeline = get_automation_timeline(token)
    if timeline:
        df = pd.DataFrame(timeline)
        chart = (
            alt.Chart(df)
            .mark_line(point=True, color="#5cb85c")
            .encode(
                x="date:T",
                y="success_rate:Q",
                tooltip=["date:T", "success_rate:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No automation timeline data available.")

    st.write("---")

    # -------------------------
    # Automation by Module
    # -------------------------
    st.subheader("🧩 Automation by Module")

    module_data = get_automation_by_module(token)
    if module_data:
        df_module = pd.DataFrame(module_data)
        chart = (
            alt.Chart(df_module)
            .mark_bar(color="#0275d8")
            .encode(
                x="module:N",
                y="usage_count:Q",
                tooltip=["module:N", "usage_count:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No module automation data available.")

    st.write("---")

    # -------------------------
    # Automation by Payer
    # -------------------------
    st.subheader("🏦 Automation by Payer")

    payer_data = get_automation_by_payer(token)
    if payer_data:
        df_payer = pd.DataFrame(payer_data)
        chart = (
            alt.Chart(df_payer)
            .mark_bar(color="#f0ad4e")
            .encode(
                x="payer_name:N",
                y="automation_success_rate:Q",
                tooltip=["payer_name:N", "automation_success_rate:Q"]
            )
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No payer automation data available.")
