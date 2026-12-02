import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_payment_portal(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/payments/{patient_id}/portal", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def make_payment(patient_id, payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/payments/{patient_id}/pay", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def create_payment_plan(patient_id, payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/payments/{patient_id}/plan", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def patient_payment_portal_page(token):
    st.title("💳 Patient Payment Portal")

    patient_id = st.text_input("Enter Patient ID")

    if not patient_id:
        return

    if st.button("Load Payment Portal"):
        with st.spinner("Loading payment data..."):
            data = get_payment_portal(patient_id, token)

        if data is None:
            st.error("Failed to load payment portal.")
            return

        # -------------------------
        # Patient Info
        # -------------------------
        st.subheader("Patient Information")
        st.write(f"**Name:** {data.get('name', '')}")
        st.write(f"**DOB:** {data.get('dob', '')}")
        st.write(f"**Payer:** {data.get('payer_name', '')}")

        st.write("---")

        # -------------------------
        # Balance Summary
        # -------------------------
        st.subheader("Balance Summary")

        st.metric("Total Balance", f"${data.get('total_balance', 0):,.2f}")
        st.metric("Insurance Paid", f"${data.get('insurance_paid', 0):,.2f}")
        st.metric("Patient Responsibility", f"${data.get('patient_responsibility', 0):,.2f}")

        st.write("---")

        # -------------------------
        # Outstanding Charges
        # -------------------------
        st.subheader("Outstanding Charges")

        charges = data.get("charges", [])
        if charges:
            df_charges = pd.DataFrame(charges)
            st.dataframe(df_charges, use_container_width=True)
        else:
            st.info("No outstanding charges.")

        st.write("---")

        # -------------------------
        # Make a Payment
        # -------------------------
        st.subheader("Make a Payment")

        amount = st.number_input("Payment Amount", min_value=0.0, value=0.0)
        method = st.selectbox("Payment Method", ["Credit Card", "Debit Card", "ACH", "Apple Pay", "Google Pay"])

        if st.button("Submit Payment"):
            payload = {
                "amount": amount,
                "method": method
            }

            with st.spinner("Processing payment..."):
                result = make_payment(patient_id, payload, token)

            if result is None:
                st.error("Payment failed.")
            else:
                st.success("Payment successful!")
                st.rerun()

        st.write("---")

        # -------------------------
        # Payment History
        # -------------------------
        st.subheader("Payment History")

        history = data.get("payment_history", [])
        if history:
            df_history = pd.DataFrame(history)
            st.dataframe(df_history, use_container_width=True)
        else:
            st.info("No payment history available.")

        st.write("---")

        # -------------------------
        # Payment Plans
        # -------------------------
        st.subheader("Payment Plans")

        plans = data.get("payment_plans", [])
        if plans:
            df_plans = pd.DataFrame(plans)
            st.dataframe(df_plans, use_container_width=True)
        else:
            st.info("No active payment plans.")

        st.write("### Create a Payment Plan")

        plan_amount = st.number_input("Total Amount", min_value=0.0, value=0.0)
        months = st.number_input("Months", min_value=1, value=6)

        if st.button("Create Payment Plan"):
            payload = {
                "total_amount": plan_amount,
                "months": months
            }

            with st.spinner("Creating payment plan..."):
                result = create_payment_plan(patient_id, payload, token)

            if result is None:
                st.error("Failed to create payment plan.")
            else:
                st.success("Payment plan created!")
                st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
