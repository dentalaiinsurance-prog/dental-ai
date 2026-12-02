import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_underpayment_list(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/underpayments/list", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def get_underpayment_details(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/underpayments/details/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def resolve_underpayment(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/underpayments/resolve", headers=headers, json=payload)
    return r.status_code == 200


def reject_underpayment(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/underpayments/reject", headers=headers, json=payload)
    return r.status_code == 200


def underpayment_review_page(token):
    st.title("⚠️ Underpayment Review")

    # -------------------------
    # Underpayment List
    # -------------------------
    st.subheader("Flagged Underpayments")

    flagged = get_underpayment_list(token)

    if flagged is None or len(flagged) == 0:
        st.info("No underpayments detected.")
        return

    selected_claim = st.selectbox(
        "Select Claim",
        [u["claim_id"] for u in flagged]
    )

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
    st.write(f"**Claim ID:** {details['claim_id']}")
    st.write(f"**Patient:** {details['patient_name']}")
    st.write(f"**Payer:** {details['payer_name']}")
    st.write(f"**Original Fee:** ${details['original_fee']}")
    st.write(f"**Allowed Amount:** ${details['allowed_amount']}")
    st.write(f"**Paid Amount:** ${details['paid_amount']}")
    st.write(f"**Expected Payment:** ${details['expected_payment']}")
    st.write(f"**Underpayment Amount:** ${details['underpayment_amount']}")

    st.write("---")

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

    st.write("---")

    # -------------------------
    # Approve Underpayment
    # -------------------------
    st.subheader("Resolve Underpayment")

    resolution_note = st.text_input("Resolution Note")

    if st.button("Approve Underpayment Resolution"):
        payload = {
            "claim_id": selected_claim,
            "note": resolution_note
        }
        if resolve_underpayment(payload, token):
            st.success("Underpayment resolved.")
        else:
            st.error("Failed to resolve underpayment.")

    st.write("---")

    # -------------------------
    # Reject Underpayment
    # -------------------------
    st.subheader("Reject Underpayment Flag")

    reject_note = st.text_input("Rejection Note")

    if st.button("Reject Underpayment Flag"):
        payload = {
            "claim_id": selected_claim,
            "note": reject_note
        }
        if reject_underpayment(payload, token):
            st.success("Underpayment flag rejected.")
        else:
            st.error("Failed to reject underpayment flag.")
