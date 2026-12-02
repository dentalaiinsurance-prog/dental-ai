import streamlit as st
import requests

BACKEND_URL = "http://backend:8000"

st.title("All Claims")

st.subheader("Stored Claims")

try:
    r = requests.get(f"{BACKEND_URL}/claims/list")
    data = r.json()

    if data.get("status") != "ok":
        st.error("Failed to load claims")
        claims = []
    else:
        claims = data.get("claims", [])

except Exception as e:
    st.error(f"Error loading claims: {e}")
    claims = []

if not claims:
    st.info("No claims found")
else:
    for claim in claims:
        st.write(f"### Claim {claim.get('claim_id')}")
        st.json(claim)
        st.divider()
