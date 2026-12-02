import streamlit as st
import pandas as pd
from api import generate_clinical_note, get_clinical_history, bulk_generate_notes

def render():
    st.title("📝 Clinical Notes Generator")

    st.write("Generate AI-powered SOAP notes and charting summaries.")

    st.subheader("Generate Note for a Patient")

    patient_id = st.text_input("Patient ID")
    procedures = st.text_area("Completed Procedures (comma separated)")
    provider = st.text_input("Provider Name")

    if st.button("Generate Note"):
        if not patient_id or not procedures or not provider:
            st.error("All fields required.")
            return

        payload = {
            "patient_id": patient_id,
            "procedures": [p.strip() for p in procedures.split(",")],
            "provider": provider
        }

        with st.spinner("Generating clinical note..."):
            result = generate_clinical_note(payload)

        if "error" in result:
            st.error(result["error"])
            return

        st.success("Clinical note generated!")

        st.subheader("Generated Note")
        st.code(result.get("note", ""), language="markdown")

    st.write("---")

    st.subheader("Clinical Note History")

    hist_id = st.text_input("Patient ID for History")

    if st.button("Load Note History"):
        if not hist_id:
            st.error("Patient ID required.")
            return

        with st.spinner("Loading history..."):
            history = get_clinical_history(hist_id)

        if "error" in history:
            st.error(history["error"])
            return

        df = pd.DataFrame(history.get("notes", []))
        st.dataframe(df, use_container_width=True)

    st.write("---")

    st.subheader("Bulk Note Generation (Today's Appointments)")

    if st.button("Generate All Notes"):
        with st.spinner("Generating notes for all patients..."):
            result = bulk_generate_notes()

        if "error" in result:
            st.error(result["error"])
            return

        st.success("Bulk notes generated!")
        df = pd.DataFrame(result.get("generated", []))
        st.dataframe(df, use_container_width=True)
