import streamlit as st
import requests
import json

API = "http://localhost:8000"

st.set_page_config(page_title="Documentation Detector", layout="wide")
st.title("📑 Documentation Detector")

claim_json = st.text_area("Claim JSON")
clinical_json = st.text_area("Clinical JSON")

if st.button("🔍 Check Documentation"):
    try:
        payload = {
            "claim": json.loads(claim_json),
            "clinical": json.loads(clinical_json)
        }
        result = requests.post(API + "/documentation/check", json=payload).json()

        st.subheader("Present Documentation")
        st.write(result["present_docs"])

        st.subheader("Missing Documentation")
        st.write(result["missing_docs"])

        st.subheader("Flags")
        st.write(result["flags"])

    except Exception as e:
        st.error(f"Invalid JSON: {e}")
