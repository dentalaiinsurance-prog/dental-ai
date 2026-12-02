import streamlit as st
import pandas as pd
from api import optimize_treatment_plan

def render():
    st.title("🦷 Treatment Plan Optimizer")

    st.write("Generate optimized treatment plans with coverage prediction and out-of-pocket estimates.")

    patient_id = st.text_input("Patient ID")
    procedures = st.text_area("Planned CDT Codes (comma separated)")

    if st.button("Optimize Plan"):
        if not patient_id or not procedures:
            st.error("Patient ID and procedures required.")
            return

        payload = {
            "patient_id": patient_id,
            "procedures": [p.strip() for p in procedures.split(",")]
        }

        with st.spinner("Optimizing treatment plan..."):
            result = optimize_treatment_plan(payload)

        if "error" in result:
            st.error(result["error"])
            return

        st.success("Treatment plan optimized!")

        st.subheader("Plan Summary")
        st.json(result.get("summary", {}))

        st.subheader("Procedure Breakdown")
        df = pd.DataFrame(result.get("procedures", []))
        st.dataframe(df, use_container_width=True)

        st.subheader("Out-of-Pocket Estimate")
        st.json(result.get("oop", {}))
