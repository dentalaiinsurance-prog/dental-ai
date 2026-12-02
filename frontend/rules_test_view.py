import streamlit as st
import requests
import json

API_TEST = "http://localhost:8000/api/rules/test"
API_TEST_ID = "http://localhost:8000/api/rules/test/"


def show_rules_test_view():
    st.title("Rule Testing Sandbox")

    mode = st.radio("Test Mode", ["Paste Claim JSON", "Load Claim by ID"])

    # -----------------------------
    # Mode 1: Paste JSON
    # -----------------------------
    if mode == "Paste Claim JSON":
        st.subheader("Paste Claim JSON")

        raw = st.text_area("Claim JSON", height=300)

        if st.button("Run Rules"):
            try:
                claim = json.loads(raw)
            except Exception as e:
                st.error(f"Invalid JSON: {e}")
                return

            resp = requests.post(API_TEST, json=claim)

            if resp.status_code != 200:
                st.error("Backend error.")
                return

            data = resp.json()
            st.subheader("Rule Results")
            st.json(data["results"])

    # -----------------------------
    # Mode 2: Load by Claim ID
    # -----------------------------
    else:
        st.subheader("Load Claim by ID")

        claim_id = st.text_input("Claim ID")

        if st.button("Run Rules"):
            resp = requests.get(API_TEST_ID + claim_id)

            if resp.status_code != 200:
                st.error("Backend error.")
                return

            data = resp.json()

            if "error" in data:
                st.error(data["error"])
                return

            st.subheader("Parsed Claim")
            st.json(data["parsed"])

            st.subheader("Rule Results")
            st.json(data["results"])
