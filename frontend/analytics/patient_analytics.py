import streamlit as st
import requests
import pandas as pd
import altair as alt

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def get_patient_analytics(query, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/analytics/patient", json=query, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# CHART HELPERS
# -------------------------
def chart_claim_volume(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_bar(color="#4A90E2").encode(
        x="month:N",
        y="claim_count:Q",
        tooltip=["month", "claim_count"]
    )
    st.altair_chart(chart, use_container_width=True)

def chart_patient_oop(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_line(color="#D0021B").encode(
        x="month:N",
        y="oop_total:Q",
        tooltip=["month", "oop_total"]
    )
    st.altair_chart(chart, use_container_width=True)

def chart_insurance_utilization(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_area(color="#7ED321").encode(
        x="month:N",
        y="utilization:Q",
        tooltip=["month", "utilization"]
    )
    st.altair_chart(chart, use_container_width=True)

def chart_denial_rate(data):
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_bar(color="#F5A623").encode(
        x="month:N",
        y="denial_rate:Q",
        tooltip=["month", "denial_rate"]
    )
    st.altair_chart(chart, use_container_width=True)

# -------------------------
# MAIN PAGE
# -------------------------
def patient_analytics_page(token):
    st.title("👤 Patient Analytics Dashboard")

    st.subheader("Filters")

    patient_name = st.text_input("Patient Name")
    payer_name = st.text_input("Payer Name")
    start_date = st.date_input("Start Date", value=None)
    end_date = st.date_input("End Date", value=None)

    query = {}

    if patient_name:
        query["patient_name"] = patient_name

    if payer_name:
        query["payer_name"] = payer_name

    if start_date:
        query["start_date"] = str(start_date)

    if end_date:
        query["end_date"] = str(end_date)

    if st.button("Run Analytics"):
        analytics = get_patient_analytics(query, token)

        if analytics is None:
            st.error("Analytics request failed.")
            return

        st.subheader("Monthly Claim Volume")
        chart_claim_volume(analytics.get("claim_volume", []))

        st.subheader("Patient Out-of-Pocket Trend")
        chart_patient_oop(analytics.get("oop_trend", []))

        st.subheader("Insurance Utilization")
        chart_insurance_utilization(analytics.get("insurance_utilization", []))

        st.subheader("Denial Rate Over Time")
        chart_denial_rate(analytics.get("denial_rate", []))

        st.subheader("Top Denial Reasons")
        for reason in analytics.get("top_denial_reasons", []):
            with st.expander(reason.get("reason", "Unknown")):
                st.write(f"**Count:** {reason.get('count', 0)}")

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
