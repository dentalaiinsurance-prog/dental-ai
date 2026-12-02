import streamlit as st
import requests

BACKEND_URL = "http://backend:8000"

st.title("Claim Audit Report")

claim_id = st.text_input("Claim ID")

if st.button("Generate Audit Report"):
    if claim_id.strip() == "":
        st.error("Claim ID required")
    else:
        try:
            r = requests.get(f"{BACKEND_URL}/automation/run/{claim_id}")
            if r.status_code != 200:
                st.error("Claim not found or automation failed")
            else:
                data = r.json()

                st.subheader("Audit Summary")

                st.write("**Claim ID:**", claim_id)
                st.write("**Status:** Completed")

                st.divider()

                st.subheader("Claim Details")
                st.json(data.get("claim", {}))

                st.subheader("EOB Details")
                st.json(data.get("eob", {}))

                st.subheader("Rule Violations")
                violations = data.get("rule_violations", [])
                if violations:
                    for v in violations:
                        st.error(v)
                else:
                    st.success("No rule violations")

                st.subheader("Underpayment Analysis")
                st.json(data.get("underpayment", {}))

                st.subheader("Appeal Letter")
                st.json(data.get("appeal", {}))

                st.subheader("Carrier Analysis")
                st.json(data.get("carrier_analysis", {}))

                st.subheader("Timeline")
                st.json(data.get("timeline", {}))

        except Exception as e:
            st.error(f"Error: {e}")
