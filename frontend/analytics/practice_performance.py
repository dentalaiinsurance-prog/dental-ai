import streamlit as st
import requests
import pandas as pd
import altair as alt

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def get_practice_performance(query, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/analytics/practice", json=query, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# CHART HELPERS
# -------------------------
def chart_payer_mix(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_arc().encode(
        theta="percentage:Q",
        color="payer_name:N",
        tooltip=["payer_name", "percentage"]
    )
    st.altair_chart(chart, use_container_width=True)

def chart_production_vs_collection(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_bar().encode(
        x="month:N",
        y="amount:Q",
        color="type:N",
        tooltip=["month", "type", "amount"]
    )
    st.altair_chart(chart, use_container_width=True)

def chart_turnaround(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_line(color="#4A90E2").encode(
        x="month:N",
        y="avg_turnaround_days:Q",
        tooltip=["month", "avg_turnaround_days"]
    )
    st.altair_chart(chart, use_container_width=True)

def chart_denials(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_bar(color="#D0021B").encode(
        x="month:N",
        y="denial_count:Q",
        tooltip=["month", "denial_count"]
    )
    st.altair_chart(chart, use_container_width=True)

# -------------------------
# MAIN PAGE
# -------------------------
def practice_performance_page(token):
    st.title("🏥 Practice Performance Dashboard")

    st.subheader("Filters")

    start_date = st.date_input("Start Date", value=None)
    end_date = st.date_input("End Date", value=None)

    query = {}

    if start_date:
        query["start_date"] = str(start_date)

    if end_date:
        query["end_date"] = str(end_date)

    if st.button("Run Analytics"):
        analytics = get_practice_performance(query, token)

        if analytics is None:
            st.error("Analytics request failed.")
            return

        # Summary Metrics
        st.subheader("Summary Metrics")

        st.metric("Total Claims", analytics.get("total_claims", 0))
        st.metric("Total Paid", f"${analytics.get('total_paid', 0):,.2f}")
        st.metric("Total Denied", analytics.get("total_denied", 0))
        st.metric("Total Underpaid", analytics.get("total_underpaid", 0))
        st.metric("Patient Responsibility", f"${analytics.get('patient_responsibility', 0):,.2f}")
        st.metric("Avg Turnaround (Days)", analytics.get("avg_turnaround", 0))

        st.write("---")

        st.subheader("Payer Mix")
        chart_payer_mix(analytics.get("payer_mix", []))

        st.subheader("Production vs Collection")
        chart_production_vs_collection(analytics.get("production_collection", []))

        st.subheader("Turnaround Time Trend")
        chart_turnaround(analytics.get("turnaround_trend", []))

        st.subheader("Denials Over Time")
        chart_denials(analytics.get("denials_over_time", []))

        st.subheader("Top Denial Reasons")
        for reason in analytics.get("top_denial_reasons", []):
            with st.expander(reason.get("reason", "Unknown")):
                st.write(f"**Count:** {reason.get('count', 0)}")

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
