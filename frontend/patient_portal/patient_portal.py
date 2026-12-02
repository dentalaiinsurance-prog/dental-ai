import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_patient_portal_data(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/patient/{patient_id}/portal", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def send_message(patient_id, message, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"message": message}
    r = requests.post(f"{API_BASE}/patient/{patient_id}/message", json=payload, headers=headers)
    return r.status_code == 200

# -------------------------
# MAIN PAGE
# -------------------------
def patient_portal_page(token):
    st.title("👨‍⚕️ Patient Portal")

    patient_id = st.text_input("Enter Patient ID")

    if not patient_id:
        return

    if st.button("Load Patient Portal"):
        with st.spinner("Loading patient data..."):
            data = get_patient_portal_data(patient_id, token)

        if data is None:
            st.error("Failed to load patient portal.")
            return

        # -------------------------
        # Patient Info
        # -------------------------
        st.subheader("Patient Information")
        st.write(f"**Name:** {data.get('name', '')}")
        st.write(f"**DOB:** {data.get('dob', '')}")
        st.write(f"**Subscriber ID:** {data.get('subscriber_id', '')}")
        st.write(f"**Payer:** {data.get('payer_name', '')}")

        st.write("---")

        # -------------------------
        # Claims
        # -------------------------
        st.subheader("Claims")
        claims = data.get("claims", [])
        if claims:
            df_claims = pd.DataFrame(claims)
            st.dataframe(df_claims, use_container_width=True)

            for claim in claims:
                with st.expander(f"Claim {claim.get('id')} — {claim.get('status')}"):
                    st.write(f"**Date of Service:** {claim.get('dos')}")
                    st.write(f"**Status:** {claim.get('status')}")
                    st.write(f"**Paid:** {claim.get('paid_amount')}")
                    st.write(f"**Allowed:** {claim.get('allowed_amount')}")
                    st.write(f"**Patient Responsibility:** {claim.get('patient_responsibility')}")

                    if st.button(f"Open Claim {claim.get('id')}", key=f"open_claim_{claim.get('id')}"):
                        st.session_state["claim"] = {"id": claim.get("id")}
                        st.session_state["page"] = "Claim Overview"
                        st.rerun()
        else:
            st.info("No claims found.")

        st.write("---")

        # -------------------------
        # EOBs
        # -------------------------
        st.subheader("EOBs")
        eobs = data.get("eobs", [])
        if eobs:
            df_eobs = pd.DataFrame(eobs)
            st.dataframe(df_eobs, use_container_width=True)
        else:
            st.info("No EOBs found.")

        st.write("---")

        # -------------------------
        # Benefits
        # -------------------------
        st.subheader("Insurance Benefits")
        benefits = data.get("benefits", [])
        if benefits:
            df_benefits = pd.DataFrame(benefits)
            st.dataframe(df_benefits, use_container_width=True)
        else:
            st.info("No benefits data available.")

        st.write("---")

        # -------------------------
        # Appointments
        # -------------------------
        st.subheader("Upcoming Appointments")
        appointments = data.get("appointments", [])
        if appointments:
            df_appts = pd.DataFrame(appointments)
            st.dataframe(df_appts, use_container_width=True)
        else:
            st.info("No upcoming appointments.")

        st.write("---")

        # -------------------------
        # Secure Messaging
        # -------------------------
        st.subheader("Secure Messaging")

        message = st.text_area("Send a message to the office")

        if st.button("Send Message"):
            if send_message(patient_id, message, token):
                st.success("Message sent successfully!")
            else:
                st.error("Failed to send message.")

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
