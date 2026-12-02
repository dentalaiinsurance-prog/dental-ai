import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"


def submit_claim(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/claims/intake", headers=headers, json=payload)
    return r.status_code, r.json() if r.status_code == 200 else None


def claim_intake_page(token):
    st.title("📝 Claim Intake")

    # -------------------------
    # Patient Information
    # -------------------------
    st.subheader("Patient Information")
    patient_name = st.text_input("Patient Name")
    patient_dob = st.date_input("Date of Birth").strftime("%Y-%m-%d")
    patient_id = st.text_input("Patient ID (optional)")

    # -------------------------
    # Provider Information
    # -------------------------
    st.subheader("Provider Information")
    provider_id = st.text_input("Provider ID")
    clinic_id = st.text_input("Clinic ID")

    # -------------------------
    # Payer Information
    # -------------------------
    st.subheader("Payer Information")
    payer_id = st.text_input("Payer ID")
    insurance_plan_id = st.text_input("Insurance Plan ID")

    # -------------------------
    # Procedures
    # -------------------------
    st.subheader("Procedures")
    procedures = st.session_state.get("procedures", [])

    proc_code = st.text_input("Procedure Code (CDT)")
    proc_fee = st.number_input("Fee ($)", min_value=0.0, step=0.01)

    if st.button("Add Procedure"):
        if proc_code:
            procedures.append({"code": proc_code, "fee": proc_fee})
            st.session_state["procedures"] = procedures
            st.success(f"Added procedure {proc_code}")
        else:
            st.error("Procedure code is required.")

    st.write("### Current Procedures")
    for p in procedures:
        st.write(f"- {p['code']} — ${p['fee']}")

    # -------------------------
    # Attachments
    # -------------------------
    st.subheader("Attachments")
    attachment_files = st.file_uploader(
        "Upload Attachments (PDF, JPG, PNG)",
        type=["pdf", "jpg", "jpeg", "png"],
        accept_multiple_files=True
    )

    encoded_attachments = []
    if attachment_files:
        for f in attachment_files:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            encoded_attachments.append({
                "filename": f.name,
                "content_type": f.type,
                "base64": encoded
            })

    # -------------------------
    # Submit Claim
    # -------------------------
    if st.button("Submit Claim"):
        payload = {
            "patient": {
                "name": patient_name,
                "dob": patient_dob,
                "patient_id": patient_id
            },
            "provider": {
                "provider_id": provider_id,
                "clinic_id": clinic_id
            },
            "payer": {
                "payer_id": payer_id,
                "insurance_plan_id": insurance_plan_id
            },
            "procedures": procedures,
            "attachments": encoded_attachments
        }

        status, response = submit_claim(payload, token)

        if status == 200:
            st.success(f"Claim submitted successfully! Claim ID: {response['claim_id']}")
            st.session_state["procedures"] = []  # reset
        else:
            st.error("Failed to submit claim.")
