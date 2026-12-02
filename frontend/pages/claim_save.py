import streamlit as st
import requests

BACKEND_URL = "http://backend:8000"

st.title("Save New Claim")

claim_id = st.text_input("Claim ID")
patient = st.text_input("Patient Name")
provider = st.text_input("Provider Name")

procedures = []

st.subheader("Procedures")
num_procs = st.number_input("Number of Procedures", min_value=0, max_value=10, value=1)

for i in range(num_procs):
    st.write(f"### Procedure {i+1}")
    code = st.text_input(f"Code {i+1}", key=f"code_{i}")
    desc = st.text_input(f"Description {i+1}", key=f"desc_{i}")
    fee = st.number_input(f"Fee {i+1}", min_value=0, max_value=5000, value=100, key=f"fee_{i}")
    procedures.append({"code": code, "description": desc, "fee": fee})

if st.button("Save Claim"):
    if not claim_id.strip():
        st.error("Claim ID is required")
    else:
        claim = {
            "claim_id": claim_id,
            "patient": patient,
            "provider": provider,
            "procedures": procedures
        }

        try:
            r = requests.post(f"{BACKEND_URL}/claims/save", json=claim)
            data = r.json()

            if data.get("status") == "ok":
                st.success(f"Claim {claim_id} saved")
            else:
                st.error(data.get("message", "Failed to save claim"))

        except Exception as e:
            st.error(f"Error: {e}")
