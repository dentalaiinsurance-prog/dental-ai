import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_claim_payment_data(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/payments/claim/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def post_payment(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/payments/post", headers=headers, json=payload)
    return r.status_code == 200, r.json() if r.status_code == 200 else None


def apply_adjustment(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/payments/adjust", headers=headers, json=payload)
    return r.status_code == 200, r.json() if r.status_code == 200 else None


def get_payment_history(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/payments/history/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def payment_posting_page(token):
    st.title("💰 Payment Posting")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    data = get_claim_payment_data(claim_id, token)

    if data is None:
        st.error("No payment data found for this claim.")
        return

    # -------------------------
    # Claim Overview
    # -------------------------
    st.subheader("Claim Overview")
    st.write(f"**Claim ID:** {claim_id}")
    st.write(f"**Patient:** {data['patient_name']}")
    st.write(f"**Payer:** {data['payer_name']}")
    st.write(f"**Original Fee:** ${data['original_fee']}")
    st.write(f"**Allowed Amount:** ${data['allowed_amount']}")
    st.write(f"**Paid Amount:** ${data['paid_amount']}")
    st.write(f"**Patient Responsibility:** ${data['patient_responsibility']}")
    st.write(f"**Remaining Balance:** ${data['remaining_balance']}")

    st.write("---")

    # -------------------------
    # Line Items
    # -------------------------
    st.subheader("Line Items")

    for line in data["lines"]:
        with st.expander(
            f"{line['code']} — Allowed ${line['allowed_amount']} — Paid ${line['paid_amount']}"
        ):
            st.write(f"**Fee:** ${line['fee']}")
            st.write(f"**Allowed:** ${line['allowed_amount']}")
            st.write(f"**Paid:** ${line['paid_amount']}")
            st.write(f"**Patient Resp:** ${line['patient_responsibility']}")

            if "adjustments" in line:
                st.write("### Adjustments")
                for adj in line["adjustments"]:
                    st.write(f"- {adj['reason']} — ${adj['amount']}")

    st.write("---")

    # -------------------------
    # Post Payment
    # -------------------------
    st.subheader("Post Payment")

    payment_amount = st.number_input("Payment Amount", min_value=0.0, step=0.01)
    payment_source = st.selectbox("Payment Source", ["ERA", "EOB", "Manual"])
    payment_note = st.text_input("Payment Note (optional)")

    if st.button("Post Payment"):
        payload = {
            "claim_id": claim_id,
            "amount": payment_amount,
            "source": payment_source,
            "note": payment_note
        }

        ok, result = post_payment(payload, token)
        if ok:
            st.success("Payment posted successfully.")
            st.json(result)
        else:
            st.error("Failed to post payment.")

    st.write("---")

    # -------------------------
    # Apply Adjustment
    # -------------------------
    st.subheader("Apply Adjustment")

    adj_reason = st.text_input("Adjustment Reason")
    adj_amount = st.number_input("Adjustment Amount", min_value=0.0, step=0.01)

    if st.button("Apply Adjustment"):
        payload = {
            "claim_id": claim_id,
            "reason": adj_reason,
            "amount": adj_amount
        }

        ok, result = apply_adjustment(payload, token)
        if ok:
            st.success("Adjustment applied.")
            st.json(result)
        else:
            st.error("Failed to apply adjustment.")

    st.write("---")

    # -------------------------
    # Payment History
    # -------------------------
    st.subheader("📘 Payment History")

    history = get_payment_history(claim_id, token)

    if history is None or len(history) == 0:
        st.info("No payment history found.")
    else:
        for h in history:
            st.write(
                f"- {h['timestamp']} — {h['type']} — ${h['amount']} — {h.get('note', '')}"
            )
