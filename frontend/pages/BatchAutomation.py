import streamlit as st
import requests

API_BASE = "http://localhost:8000/automation"


def run_batch(clinic_id: str, claim_ids: list):
    try:
        response = requests.post(
            f"{API_BASE}/batch/{clinic_id}",
            json={"claim_ids": claim_ids}
        )
        return response.json().get("batch", {})
    except Exception:
        return {}


st.title("📦 Batch Claim Automation")
st.caption("Run automation on multiple claims at once.")

clinic_id = st.text_input("Clinic ID", "clinic_001")
claim_list_text = st.text_area("Claim IDs (one per line)")

if st.button("Run Batch Automation"):
    claim_ids = [c.strip() for c in claim_list_text.split("\n") if c.strip()]

    if not claim_ids:
        st.error("Please enter at least one claim ID.")
    else:
        batch = run_batch(clinic_id, claim_ids)

        if not batch:
            st.error("Batch automation failed or API unavailable.")
        else:
            st.success(f"Processed {batch['total_claims']} claims")

            for item in batch["results"]:
                claim_id = item["claim_id"]
                status = item["status"]

                with st.expander(f"Claim {claim_id} — {status}"):
                    st.write(item)
