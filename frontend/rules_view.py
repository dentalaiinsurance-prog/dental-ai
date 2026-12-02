import streamlit as st
import requests

API_URL = "http://localhost:8000/api/rules/"


def show_rules_view():
    st.title("Insurance Plan Rules Checker")

    claim_id = st.text_input("Enter Claim ID")

    if st.button("Check Rules"):
        if not claim_id:
            st.error("Please enter a claim ID.")
            return

        with st.spinner("Evaluating rules..."):
            resp = requests.get(API_URL + claim_id)

        if resp.status_code != 200:
            st.error("Backend error.")
            return

        data = resp.json()

        if "error" in data:
            st.error(data["error"])
            return

        st.subheader("Rule Evaluation Results")

        for r in data["rules"]:
            level = r["level"].upper()
            msg = r["message"]

            if level == "ERROR":
                st.error(f"{r['rule']}: {msg}")
            elif level == "WARNING":
                st.warning(f"{r['rule']}: {msg}")
            else:
                st.info(f"{r['rule']}: {msg}")
