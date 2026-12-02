import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_payments(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim-payments/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def add_payment(claim_id, payment_type, amount, notes, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "payment_type": payment_type,
        "amount": amount,
        "notes": notes
    }
    r = requests.post(f"{API_BASE}/claim-payments/{claim_id}/add", headers=headers, json=payload)
    return r.status_code == 200


def claim_payments_page(token):
    st.title("Claim Payments")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    st.subheader("Add Payment")

    payment_type = st.selectbox("Payment Type", ["insurance", "patient"])
    amount = st.number_input("Amount", min_value=0.0, step=0.01)
    notes = st.text_area("Notes")

    if st.button("Post Payment"):
        if add_payment(claim_id, payment_type, amount, notes, token):
            st.success("Payment posted successfully.")
        else:
            st.error("Failed to post payment.")

    st.subheader("Payment History")

    payments = get_payments(claim_id, token)

    if payments is None or len(payments) == 0:
        st.info("No payments found for this claim.")
        return

    total_insurance = 0
    total_patient = 0

    for p in payments:
        if p["payment_type"] == "insurance":
            total_insurance += p["amount"]
        else:
            total_patient += p["amount"]

        with st.expander(f"{p['timestamp']} — {p['payment_type'].capitalize()} — ${p['amount']}"):
            st.write(f"**Posted By:** {p.get('user_name', 'N/A')}")
            st.write(f"**Notes:** {p['notes']}")

    st.subheader("Totals")
    st.write(f"**Insurance Payments:** ${total_insurance}")
    st.write(f"**Patient Payments:** ${total_patient}")
    st.write(f"**Total Payments:** ${total_insurance + total_patient}")
