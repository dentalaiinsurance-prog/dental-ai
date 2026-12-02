import streamlit as st
import pandas as pd

from api import (
    get_automation_brain_status,
    run_full_automation_for_claim,
    run_full_automation_for_patient,
    run_daily_automation_cycle,
)

def render():
    st.title("🧠 Unified Automation Brain")

    # Status
    st.subheader("Automation Brain Status")
    if st.button("Refresh Status"):
        with st.spinner("Checking automation brain..."):
            status = get_automation_brain_status()
        st.json(status)

    st.markdown("---")

    # Claim-level automation
    st.subheader("Run Automation for a Single Claim")
    claim_id = st.text_input("Claim ID", key="ab_claim_id")
    if st.button("Run Claim Automation"):
        if not claim_id:
            st.error("Claim ID required.")
        else:
            with st.spinner("Running full automation pipeline for claim..."):
                result = run_full_automation_for_claim(claim_id)
            st.json(result)

    st.markdown("---")

    # Patient-level automation
    st.subheader("Run Automation for a Single Patient")
    patient_id = st.text_input("Patient ID", key="ab_patient_id")
    if st.button("Run Patient Automation"):
        if not patient_id:
            st.error("Patient ID required.")
        else:
            with st.spinner("Running full automation pipeline for patient..."):
                result = run_full_automation_for_patient(patient_id)
            st.json(result)

    st.markdown("---")

    # Daily cycle
    st.subheader("Run Daily Automation Cycle")
    if st.button("Run Daily Cycle"):
        with st.spinner("Running daily automation cycle (claims, EOBs, ERAs, notes, communications)..."):
            result = run_daily_automation_cycle()
        st.json(result)
