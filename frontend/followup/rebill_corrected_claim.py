import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"


def get_original_claim(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claims/original/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def submit_corrected_claim(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/claims/rebill", headers=headers, json=payload)
    return r.status_code == 200, r.json() if r.status_code == 200 else None


def rebill_corrected_claim_page(token):
    st.title("🔄 Rebill / Corrected Claim")

    claim_id = st.text_input("Enter Claim ID to Correct")

    if not claim_id:
        return

    original = get_original_claim(claim_id, token)

    if original is None:
        st.error("Original claim not found.")
        return

    # -------------------------
    # Original Claim Overview
    # -------------------------
    st.subheader("Original Claim Overview")
    st.write(f"**Claim ID:** {original['claim_id']}")
    st.write(f"**Patient:** {original['patient']['name']}")
    st.write(f"**Payer:** {original['payer']['payer_name']}")
    st.write(f"**Original Fee:** ${original['total_fee']}")
    st.write(f"**Status:** {original['status']}")

    st.write("---")

    # -------------------------
    # Corrected Procedures
    # -------------------------
    st.subheader("Corrected Procedures")

    corrected_procs = []

    for p in original["procedures"]:
        with st.expander(f"{p['code']} — ${p['fee']}"):
            new_code = st.text_input(
                f"Corrected Code for {p['code']}",
                value=p["code"],
                key=f"code_{p['code']}"
            )
            new_fee = st.number_input(
                f"Corrected Fee for {p['code']}",
                value=float(p["fee"]),
                step=0.01,
                key=f"fee_{p['code']}"
            )
            corrected_procs.append({"code": new_code, "fee": new_fee})

    st.write("---")

    # -------------------------
    # Corrected Attachments
    # -------------------------
    st.subheader("Corrected Attachments")

    files = st.file_uploader(
        "Upload corrected attachments",
        type=["pdf", "jpg", "jpeg", "png"],
        accept_multiple_files=True
    )

    corrected_attachments = []
    if files:
        for f in files:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            corrected_attachments.append({
                "filename": f.name,
                "content_type": f.type,
                "base64": encoded
            })

    st.write("---")

    # -------------------------
    # Payer Requested Corrections
    # -------------------------
    st.subheader("Payer Requested Corrections")

    payer_notes = st.text_area(
        "Enter payer instructions (from denial or follow‑up)",
        height=150
    )

    st.write("---")

    # -------------------------
    # Submit Corrected Claim
    # -------------------------
    st.subheader("Submit Corrected Claim")

    if st.button("Submit Rebill"):
        payload = {
            "original_claim_id": claim_id,
            "corrected_procedures": corrected_procs,
            "corrected_attachments": corrected_attachments,
            "payer_notes": payer_notes
        }

        ok, result = submit_corrected_claim(payload, token)

        if ok:
            st.success("Corrected claim submitted successfully.")
            st.json(result)
        else:
            st.error("Failed to submit corrected claim.")
