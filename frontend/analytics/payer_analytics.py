import streamlit as st
import requests
import pandas as pd
import altair as alt

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def get_payer_analytics(query, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/analytics/payer", json=query, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# CHART HELPERS
# -------------------------
def chart_denial_rate(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_bar(color="#D0021B").encode(
        x="payer_name:N",
        y="denial_rate:Q",
        tooltip=["payer_name", "denial_rate"]
    )
    st.altair_chart(chart, use_container_width=True)

def chart_avg_allowed(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_bar(color="#4A90E2").encode(
        x="payer_name:N",
        y="avg_allowed:Q",
        tooltip=["payer_name", "avg_allowed"]
    )
    st.altair_chart(chart, use_container_width=True)

def chart_avg_paid(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_bar(color="#7ED321").encode(
        x="payer_name:N",
        y="avg_paid:Q",
        tooltip=["payer_name", "avg_paid"]
    )
    st.altair_chart(chart, use_container_width=True)

def chart_turnaround(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_line(color="#F5A623").encode(
        x="payer_name:N",
        y="avg_turnaround_days:Q",
        tooltip=["payer_name", "avg_turnaround_days"]
    )
    st.altair_chart(chart, use_container_width=True)

# -------------------------
# MAIN PAGE
# -------------------------
def payer_analytics_page(token):
    st.title("📊 Payer Analytics Dashboard")

    st.subheader("Filters")

    payer_name = st.text_input("Payer Name")
    start_date = st.date_input("Start Date", value=None)
    end_date = st.date_input("End Date", value=None)

    query = {}

    if payer_name:
        query["payer_name"] = payer_name

    if start_date:
        query["start_date"] = str(start_date)

    if end_date:
        query["end_date"] = str(end_date)

    if st.button("Run Analytics"):
        analytics = get_payer_analytics(query, token)

        if analytics is None:
            st.error("Analytics request failed.")
            return

        st.subheader("Denial Rate by Payer")
        chart_denial_rate(analytics.get("denial_rate", []))

        st.subheader("Average Allowed Amount")
        chart_avg_allowed(analytics.get("avg_allowed", []))

        st.subheader("Average Paid Amount")
        chart_avg_paid(analytics.get("avg_paid", []))

        st.subheader("Turnaround Time (Days)")
        chart_turnaround(analytics.get("turnaround", []))

        st.subheader("Top Denial Reasons")
        for reason in analytics.get("top_denial_reasons", []):
            with st.expander(reason.get("reason", "Unknown")):
                st.write(f"**Count:** {reason.get('count', 0)}")

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
