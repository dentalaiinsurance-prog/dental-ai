import streamlit as st
import requests

API_BASE = "http://127.0.0.1:8000"

def get_underpayment_list(token=None):
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    r = requests.get(f"{API_BASE}/underpayments/list", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_underpayment_details(claim_id, token=None):
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    r = requests.get(f"{API_BASE}/underpayments/details/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def resolve_underpayment(claim_id, note, token=None):
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    payload = {"claim_id": claim_id, "note": note}
    r = requests.post(f"{API_BASE}/underpayments/resolve", json=payload, headers=headers)
    return r.status_code == 200

def reject_underpayment(claim_id, note, token=None):
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    payload = {"claim_id": claim_id, "note": note}
    r = requests.post(f"{API_BASE}/underpayments/reject", json=payload, headers=headers)
    return r.status_code == 200

def render():
    st.title("⚠️ Underpayment Review")

    token = st.session_state.get("token")

    # -------------------------
    # Underpayment List
    # -------------------------
    st.subheader("Flagged Underpayments")

    flagged = get_underpayment_list(token)

    if not flagged:
        st.info("No underpayments detected.")
        return

    claim_ids = [u["claim_id"] for u in flagged]

    selected_claim = st.selectbox("Select Claim", claim_ids)

    if not selected_claim:
        return

    details = get_underpayment_details(selected_claim, token)

    if details is None:
        st.error("Underpayment details not found.")
        return

    # -------------------------
    # Claim Overview
    # -------------------------
    st.subheader("Claim Overview")

    st.markdown(
        f"""
        <div style="
            padding: 12px;
            margin-bottom: 10px;
            border-left: 6px solid #E67E22;
            background-color: #FFF7E6;
            border-radius: 6px;
        ">
            <strong>Claim ID:</strong> {details['claim_id']}<br>
            <strong>Patient:</strong> {details['patient_name']}<br>
            <strong>Payer:</strong> {details['payer_name']}<br>
            <strong>Original Fee:</strong> ${details['original_fee']}<br>
            <strong>Allowed Amount:</strong> ${details['allowed_amount']}<br>
            <strong>Paid Amount:</strong> ${details['paid_amount']}<br>
            <strong>Expected Payment:</strong> ${details['expected_payment']}<br>
            <strong>Underpayment Amount:</strong> ${details['underpayment_amount']}
        </div>
        """,
        unsafe_allow_html=True
    )

    # -------------------------
    # Line-Level Discrepancies
    # -------------------------
    st.subheader("Line-Level Discrepancies")

    for line in details["lines"]:
        with st.expander(
            f"{line['code']} — Expected ${line['expected']} — Paid ${line['paid']}"
        ):
            st.write(f"**Fee:** ${line['fee']}")
            st.write(f"**Allowed:** ${line['allowed']}")
            st.write(f"**Paid:** ${line['paid']}")
            st.write(f"**Expected:** ${line['expected']}")
            st.write(f"**Difference:** ${line['difference']}")

            if "adjustments" in line:
                st.write("### Adjustments")
                for adj in line["adjustments"]:
                    st.write(f"- {adj['reason']} — ${adj['amount']}")

    # -------------------------
    # Approve Underpayment
    # -------------------------
    st.subheader("Resolve Underpayment")

    resolution_note = st.text_input("Resolution Note")

    if st.button("Approve Underpayment Resolution"):
        if resolve_underpayment(selected_claim, resolution_note, token):
            st.success("Underpayment resolved.")
        else:
            st.error("Failed to resolve underpayment.")

    # -------------------------
    # Reject Underpayment
    # -------------------------
    st.subheader("Reject Underpayment Flag")

    reject_note = st.text_input("Rejection Note")

    if st.button("Reject Underpayment Flag"):
        if reject_underpayment(selected_claim, reject_note, token):
            st.success("Underpayment flag rejected.")
        else:
            st.error("Failed to reject underpayment.")
