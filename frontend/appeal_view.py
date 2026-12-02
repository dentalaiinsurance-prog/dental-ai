import streamlit as st
import requests

API_URL = "http://localhost:8000/api/appeal/"


def show_appeal_view():
    st.title("Appeal Letter Generator")

    claim_id = st.text_input("Enter Claim ID")

    if st.button("Generate Appeal Letter"):
        if not claim_id:
            st.error("Please enter a claim ID.")
            return

        with st.spinner("Generating appeal letter..."):
            resp = requests.get(API_URL + claim_id)

        if resp.status_code != 200:
            st.error("Backend error.")
            return

        data = resp.json()

        if "error" in data:
            st.error(data["error"])
            return

        st.subheader("Generated Appeal Letter")
        st.text_area("Appeal Letter", data["appeal_letter"], height=400)
