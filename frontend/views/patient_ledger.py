import streamlit as st
import pandas as pd
from api import get_patient_ledger

def render():
    st.title("📒 Patient Ledger")

    patient_id = st.text_input("Patient ID")

    if st.button("Load Ledger"):
        if not patient_id:
            st.error("Patient ID required.")
            return

        with st.spinner("Loading ledger..."):
            data = get_patient_ledger(patient_id)

        if "error" in data:
            st.error(data["error"])
            return

        st.subheader("Patient Info")
        st.json(data.get("patient", {}))

        st.subheader("Ledger Entries")
        df = pd.DataFrame(data.get("ledger", []))
        st.dataframe(df, use_container_width=True)

        st.subheader("Balance Summary")
        st.json(data.get("balance", {}))
