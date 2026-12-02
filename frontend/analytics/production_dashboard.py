import streamlit as st
import requests
import pandas as pd
import time

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_production_summary(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/production/summary", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_provider_breakdown(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/production/providers", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_location_breakdown(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/production/locations", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_procedure_mix(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/production/procedures", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_realtime_events(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/analytics/production/events", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def production_dashboard_page(token):
    st.title("📊 Real‑Time Production Dashboard")

    refresh_rate = st.slider("Auto‑Refresh (seconds)", 5, 60, 15)

    placeholder = st.empty()

    while True:
        with placeholder.container():
            with st.spinner("Loading real‑time production data..."):
                summary = get_production_summary(token)
                providers = get_provider_breakdown(token)
                locations = get_location_breakdown(token)
                procedures = get_procedure_mix(token)
                events = get_realtime_events(token)

            if summary is None:
                st.error("Failed to load production data.")
                return

            # -------------------------
            # Summary Metrics
            # -------------------------
            st.subheader("Production Summary")

            col1, col2, col3 = st.columns(3)
            col1.metric("Today’s Production", f"${summary.get('today', 0):,.2f}")
            col2.metric("Month‑to‑Date", f"${summary.get('month', 0):,.2f}")
            col3.metric("Year‑to‑Date", f"${summary.get('year', 0):,.2f}")

            st.write("---")

            # -------------------------
            # Provider Breakdown
            # -------------------------
            st.subheader("Provider Production")

            df_providers = pd.DataFrame(providers)
            st.dataframe(df_providers, use_container_width=True)

            st.write("---")

            # -------------------------
            # Location Breakdown
            # -------------------------
            st.subheader("Location Production")

            df_locations = pd.DataFrame(locations)
            st.dataframe(df_locations, use_container_width=True)

            st.write("---")

            # -------------------------
            # Procedure Mix
            # -------------------------
            st.subheader("Procedure Mix")

            df_procedures = pd.DataFrame(procedures)
            st.dataframe(df_procedures, use_container_width=True)

            st.write("---")

            # -------------------------
            # Real‑Time Events
            # -------------------------
            st.subheader("Real‑Time Events")

            if events:
                for e in events:
                    st.write(f"• {e}")
            else:
                st.info("No recent events.")

        time.sleep(refresh_rate)

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
