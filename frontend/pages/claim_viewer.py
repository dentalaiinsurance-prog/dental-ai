import streamlit as st
import requests

BACKEND_URL = "http://backend:8000"

st.title("Claim Viewer")

claim_id = st.text_input("Enter Claim ID")

if st.button("Load Claim"):
    if not claim_id.strip():
        st.error("Claim ID is required")
    else:
        try:
            r = requests.get(f"{BACKEND_URL}/claims/get/{claim_id}")
            data = r.json()

            if data.get("status") != "ok":
                st.error(data.get("message", "Failed to load claim"))
            else:
                st.subheader(f"Claim {claim_id}")
                st.json(data.get("claim", {}))

        except Exception as e:
            st.error(f"Error: {e}")
