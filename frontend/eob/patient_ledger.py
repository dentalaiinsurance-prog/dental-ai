import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_patient_ledger(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/ledger/patient/{patient_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def patient_ledger_page(token):
    st.title("📚 Patient Ledger")

    patient_id = st.text_input("Enter Patient ID")

    if not patient_id:
        return

    ledger = get_patient_ledger(patient_id, token)

    if ledger is None:
        st.error("No ledger found for this patient.")
        return

    # -------------------------
    # Patient Overview
    # -------------------------
    st.subheader("Patient Overview")
    st.write(f"**Patient ID:** {patient_id}")
    st.write(f"**Patient Name:** {ledger['patient_name']}")
    st.write(f"**Total Charges:** ${ledger['total_charges']}")
    st.write(f"**Total Payments:** ${ledger['total_payments']}")
    st.write(f"**Total Adjustments:** ${ledger['total_adjustments']}")
    st.write(f"**Remaining Balance:** ${ledger['remaining_balance']}")

    st.write("---")

    # -------------------------
    # Claims
    # -------------------------
    st.subheader("📝 Claims")

    for claim in ledger["claims"]:
        with st.expander(
            f"Claim {claim['claim_id']} — Fee ${claim['fee']} — Balance ${claim['remaining_balance']}"
        ):
            st.write(f"**Claim ID:** {claim['claim_id']}")
            st.write(f"**Date:** {claim['date']}")
            st.write(f"**Fee:** ${claim['fee']}")
            st.write(f"**Allowed:** ${claim['allowed_amount']}")
            st.write(f"**Paid:** ${claim['paid_amount']}")
            st.write(f"**Patient Responsibility:** ${claim['patient_responsibility']}")
            st.write(f"**Remaining Balance:** ${claim['remaining_balance']}")

            st.write("### Procedures")
            for p in claim["procedures"]:
                st.write(f"- {p['code']} — ${p['fee']}")

    st.write("---")

    # -------------------------
    # Payments
    # -------------------------
    st.subheader("💰 Payments")

    for pay in ledger["payments"]:
        st.write(
            f"- {pay['timestamp']} — ${pay['amount']} — {pay['source']} — {pay.get('note', '')}"
        )

    st.write("---")

    # -------------------------
    # Adjustments
    # -------------------------
    st.subheader("⚖️ Adjustments")

    for adj in ledger["adjustments"]:
        st.write(
            f"- {adj['timestamp']} — {adj['reason']} — ${adj['amount']}"
        )

    st.write("---")

    # -------------------------
    # Underpayments
    # -------------------------
    st.subheader("⚠️ Underpayments")

    if len(ledger["underpayments"]) == 0:
        st.info("No underpayments for this patient.")
    else:
        for u in ledger["underpayments"]:
            with st.expander(
                f"Claim {u['claim_id']} — Underpaid ${u['underpayment_amount']}"
            ):
                st.write(f"**Claim ID:** {u['claim_id']}")
                st.write(f"**Expected:** ${u['expected_payment']}")
                st.write(f"**Paid:** ${u['paid_amount']}")
                st.write(f"**Difference:** ${u['underpayment_amount']}")
                st.write(f"**Status:** {u['status']}")
                st.write(f"**Note:** {u.get('note', '')}")

    st.write("---")

    # -------------------------
    # Final Balance
    # -------------------------
    st.subheader("📘 Final Balance Summary")
    st.write(f"**Total Charges:** ${ledger['total_charges']}")
    st.write(f"**Total Payments:** ${ledger['total_payments']}")
    st.write(f"**Total Adjustments:** ${ledger['total_adjustments']}")
    st.write(f"**Remaining Balance:** ${ledger['remaining_balance']}")
