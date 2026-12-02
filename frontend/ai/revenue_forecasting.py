import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_forecast_summary(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/forecast/summary", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_forecast_breakdown(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/forecast/breakdown", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_forecast_factors(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/forecast/factors", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_cashflow_projection(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ai/forecast/cashflow", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def revenue_forecasting_page(token):
    st.title("📈 Automated Revenue Forecasting AI")

    if st.button("Generate Forecast"):
        with st.spinner("AI is generating your revenue forecast..."):
            summary = get_forecast_summary(token)
            breakdown = get_forecast_breakdown(token)
            factors = get_forecast_factors(token)
            cashflow = get_cashflow_projection(token)

        if summary is None:
            st.error("Failed to generate forecast.")
            return

        # -------------------------
        # Summary Metrics
        # -------------------------
        st.subheader("Forecast Summary")

        col1, col2, col3 = st.columns(3)
        col1.metric("Next 7 Days", f"${summary.get('week', 0):,.2f}")
        col2.metric("Next 30 Days", f"${summary.get('month', 0):,.2f}")
        col3.metric("Next 90 Days", f"${summary.get('quarter', 0):,.2f}")

        st.write("---")

        # -------------------------
        # Breakdown by Category
        # -------------------------
        st.subheader("Revenue Breakdown")

        df_breakdown = pd.DataFrame(breakdown)
        st.dataframe(df_breakdown, use_container_width=True)

        st.write("---")

        # -------------------------
        # Forecast Factors
        # -------------------------
        st.subheader("AI Forecast Factors")

        df_factors = pd.DataFrame(factors)
        st.dataframe(df_factors, use_container_width=True)

        st.write("---")

        # -------------------------
        # Cashflow Projection
        # -------------------------
        st.subheader("Cashflow Projection")

        df_cashflow = pd.DataFrame(cashflow)
        st.dataframe(df_cashflow, use_container_width=True)

        st.write("---")

        # -------------------------
        # AI Recommendations
        # -------------------------
        st.subheader("AI Recommendations")

        if summary.get("recommendations"):
            for r in summary["recommendations"]:
                st.write(f"• {r}")
        else:
            st.info("No recommendations available.")

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
