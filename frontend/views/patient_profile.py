import streamlit as st
import pandas as pd
from api import get_patient_profile

def render():
    st.title("👤 Unified Patient Profile")

    patient_id = st.text_input("Enter Patient ID")

    if st.button("Load Patient Profile"):
        if not patient_id:
            st.error("Patient ID required.")
            return

        with st.spinner("Loading unified patient profile..."):
            data = get_patient_profile(patient_id)

        if "error" in data:
            st.error(data["error"])
            return

        # -------------------------
        # Patient Info
        -------------------------
        st.subheader("Patient Information")
        st.json(data.get("patient_info", {}))

        # -------------------------
        # Insurance
        -------------------------
        st.subheader("Insurance Information")
        st.json(data.get("insurance", {}))

        # -------------------------
        # Eligibility
        -------------------------
        st.subheader("Eligibility Summary")
        st.json(data.get("eligibility", {}))

        # -------------------------
        # Ledger
        -------------------------
        st.subheader("Ledger")
        ledger_df = pd.DataFrame(data.get("ledger", []))
        st.dataframe(ledger_df, use_container_width=True)

        # -------------------------
        # AR Summary
        -------------------------
        st.subheader("Accounts Receivable")
        st.json(data.get("ar_summary", {}))

        # -------------------------
        # Treatment Plans
        -------------------------
        st.subheader("Treatment Plans")
        tp_df = pd.DataFrame(data.get("treatment_plans", []))
        st.dataframe(tp_df, use_container_width=True)

        # -------------------------
        # Clinical Notes
        -------------------------
        st.subheader("Clinical Notes")
        notes_df = pd.DataFrame(data.get("clinical_notes", []))
        st.dataframe(notes_df, use_container_width=True)

        # -------------------------
        # Claims
        -------------------------
        st.subheader("Claims")
        claims_df = pd.DataFrame(data.get("claims", []))
        st.dataframe(claims_df, use_container_width=True)

        # -------------------------
        # EOBs
        -------------------------
        st.subheader("EOBs")
        eob_df = pd.DataFrame(data.get("eobs", []))
        st.dataframe(eob_df, use_container_width=True)

        # -------------------------
        # ERAs
        -------------------------
        st.subheader("ERAs")
        era_df = pd.DataFrame(data.get("eras", []))
        st.dataframe(era_df, use_container_width=True)

        # -------------------------
        # Communications
        -------------------------
        st.subheader("Communication History")
        comm_df = pd.DataFrame(data.get("communications", []))
        st.dataframe(comm_df, use_container_width=True)

        # -------------------------
        # Attachments
        -------------------------
        st.subheader("Attachments")
        attach_df = pd.DataFrame(data.get("attachments", []))
        st.dataframe(attach_df, use_container_width=True)
