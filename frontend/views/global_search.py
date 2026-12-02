import streamlit as st
import pandas as pd
from api import global_search

def render():
    st.title("🔍 Global Search Engine")

    query = st.text_input("Search anything (patient, claim, note, EOB, ERA, ledger, etc.)")

    if st.button("Search"):
        if not query:
            st.error("Please enter a search term.")
            return

        with st.spinner("Searching across all modules..."):
            results = global_search(query)

        if "error" in results:
            st.error(results["error"])
            return

        # Patients
        st.subheader("Patients")
        st.dataframe(pd.DataFrame(results.get("patients", [])), use_container_width=True)

        # Claims
        st.subheader("Claims")
        st.dataframe(pd.DataFrame(results.get("claims", [])), use_container_width=True)

        # Notes
        st.subheader("Clinical Notes")
        st.dataframe(pd.DataFrame(results.get("notes", [])), use_container_width=True)

        # EOBs
        st.subheader("EOBs")
        st.dataframe(pd.DataFrame(results.get("eobs", [])), use_container_width=True)

        # ERAs
        st.subheader("ERAs")
        st.dataframe(pd.DataFrame(results.get("eras", [])), use_container_width=True)

        # Ledger
        st.subheader("Ledger Entries")
        st.dataframe(pd.DataFrame(results.get("ledger", [])), use_container_width=True)

        # Communications
        st.subheader("Communications")
        st.dataframe(pd.DataFrame(results.get("communications", [])), use_container_width=True)

        # Attachments
        st.subheader("Attachments")
        st.dataframe(pd.DataFrame(results.get("attachments", [])), use_container_width=True)

        # Treatment Plans
        st.subheader("Treatment Plans")
        st.dataframe(pd.DataFrame(results.get("treatment_plans", [])), use_container_width=True)

        # Eligibility
        st.subheader("Eligibility Records")
        st.dataframe(pd.DataFrame(results.get("eligibility", [])), use_container_width=True)

        # Underpayments
        st.subheader("Underpayments")
        st.dataframe(pd.DataFrame(results.get("underpayments", [])), use_container_width=True)

        # Denials
        st.subheader("Denials")
        st.dataframe(pd.DataFrame(results.get("denials", [])), use_container_width=True)
