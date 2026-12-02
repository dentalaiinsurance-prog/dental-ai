import streamlit as st
import requests

BACKEND_URL = "http://backend:8000"

st.title("Enqueue Claim")

claim_id = st.text_input("Claim ID")

if st.button("Enqueue"):
    if claim_id.strip() == "":
        st.error("Claim ID required")
    else:
        try:
            r = requests.post(f"{BACKEND_URL}/queue/enqueue/{claim_id}")
            if r.status_code == 200:
                st.success(f"Claim {claim_id} added to queue")
            else:
                st.error("Failed to enqueue claim")
        except Exception as e:
            st.error(f"Error: {e}")
