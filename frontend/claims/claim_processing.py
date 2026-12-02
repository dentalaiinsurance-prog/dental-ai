import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_pending_claims(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claims/processing/pending", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def validate_claim(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/claims/processing/validate/{claim_id}", headers=headers)
    return r.status_code == 200, r.json() if r.status_code == 200 else None


def submit_to_payer(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/claims/processing/submit/{claim_id}", headers=headers)
    return r.status_code == 200


def move_to_queue(claim_id, queue_name, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"queue": queue_name}
    r = requests.post(f"{API_BASE}/claims/processing/move/{claim_id}", headers=headers, json=payload)
    return r.status_code == 200


def claim_processing_page(token):
    st.title("⚙️ Claim Processing")

    st.subheader("Pending Claims")

    claims = get_pending_claims(token)

    if claims is None or len(claims) == 0:
        st.info("No pending claims found.")
        return

    for claim in claims:
        with st.expander(f"Claim {claim['id']} — {claim['patient_name']} — {claim['status']}"):

            # -------------------------
            # Claim Overview
            # -------------------------
            st.write(f"**Patient:** {claim['patient_name']}")
            st.write(f"**Provider:** {claim['provider_name']}")
            st.write(f"**Payer:** {claim['payer_name']}")
            st.write(f"**Created At:** {claim['created_at']}")

            # -------------------------
            # Procedures
            # -------------------------
            st.write("### Procedures")
            for p in claim["procedures"]:
                st.write(f"- {p['code']} — ${p['fee']}")

            st.write("---")

            # -------------------------
            # Actions
            # -------------------------
            st.write("### Actions")

            # Validate Claim
            if st.button(f"Validate Claim {claim['id']}", key=f"validate_{claim['id']}"):
                ok, result = validate_claim(claim["id"], token)
                if ok:
                    st.success("Claim validated successfully.")
                    st.json(result)
                else:
                    st.error("Validation failed.")

            # Submit Claim
            if st.button(f"Submit to Payer {claim['id']}", key=f"submit_{claim['id']}"):
                if submit_to_payer(claim["id"], token):
                    st.success("Claim submitted to payer.")
                else:
                    st.error("Failed to submit claim.")

            # Routing
            queue_name = st.selectbox(
                f"Move Claim {claim['id']} to Queue",
                ["billing_team", "automation_queue", "appeals_team", "supervisor_review"],
                key=f"queue_{claim['id']}"
            )

            if st.button(f"Move Claim {claim['id']}", key=f"move_{claim['id']}"):
                if move_to_queue(claim["id"], queue_name, token):
                    st.success(f"Claim moved to {queue_name}.")
                else:
                    st.error("Failed to move claim.")
