import streamlit as st
import requests
import json

BACKEND_URL = "http://backend:8000"

st.title("Claim Audit Export")

claim_id = st.text_input("Claim ID")

if st.button("Export Audit Report"):
    if claim_id.strip() == "":
        st.error("Claim ID required")
    else:
        try:
            r = requests.get(f"{BACKEND_URL}/automation/run/{claim_id}")
            if r.status_code != 200:
                st.error("Claim not found or automation failed")
            else:
                data = r.json()

                export_data = {
                    "claim_id": claim_id,
                    "claim": data.get("claim", {}),
                    "eob": data.get("eob", {}),
                    "rule_violations": data.get("rule_violations", []),
                    "underpayment": data.get("underpayment", {}),
                    "appeal": data.get("appeal", {}),
                    "carrier_analysis": data.get("carrier_analysis", {}),
                    "timeline": data.get("timeline", {})
                }

                json_str = json.dumps(export_data, indent=4)

                st.subheader("Exported JSON")
                st.code(json_str, language="json")

                st.download_button(
                    label="Download Audit Report JSON",
                    data=json_str,
                    file_name=f"claim_audit_{claim_id}.json",
                    mime="application/json"
                )

        except Exception as e:
            st.error(f"Error: {e}")
