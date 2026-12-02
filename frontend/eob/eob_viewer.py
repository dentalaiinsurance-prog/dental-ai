import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_parsed_eob(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/eob/ocr/parsed/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_eob_pdf(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/eob/pdf/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.content

# -------------------------
# PDF VIEWER
# -------------------------
def display_pdf(pdf_bytes):
    if not pdf_bytes:
        st.error("PDF not available.")
        return

    base64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")
    pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="700px"></iframe>'
    st.markdown(pdf_display, unsafe_allow_html=True)

# -------------------------
# PARSED EOB TABLE
# -------------------------
def parsed_eob_ui(parsed):
    st.subheader("📄 Parsed EOB Data")

    st.write(f"**Claim ID:** {parsed.get('claim_id', '')}")
    st.write(f"**Payer:** {parsed.get('payer_name', '')}")
    st.write(f"**Processed Date:** {parsed.get('processed_date', '')}")

    st.write("---")
    st.subheader("Line Items")

    for line in parsed.get("lines", []):
        with st.expander(
            f"{line.get('code', '')} — Allowed ${line.get('allowed_amount', 0)} — Paid ${line.get('paid_amount', 0)}"
        ):
            st.write(f"**Fee:** ${line.get('fee', 0)}")
            st.write(f"**Allowed:** ${line.get('allowed_amount', 0)}")
            st.write(f"**Paid:** ${line.get('paid_amount', 0)}")
            st.write(f"**Patient Responsibility:** ${line.get('patient_responsibility', 0)}")

            if "adjustments" in line:
                st.write("### Adjustments")
                for adj in line["adjustments"]:
                    st.write(f"- {adj.get('reason', '')} — ${adj.get('amount', 0)}")

    st.write("---")
    st.subheader("Raw OCR Text")
    st.text_area("OCR Output", parsed.get("raw_text", ""), height=300)

# -------------------------
# MAIN PAGE
# -------------------------
def eob_viewer_page(token):
    st.title("📄 EOB Viewer")

    # If user clicked from Claim Overview
    if "claim" in st.session_state:
        claim_id = st.session_state["claim"].get("id", "")
    else:
        claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    # Load parsed EOB
    parsed = get_parsed_eob(claim_id, token)

    if parsed is None:
        st.error("No parsed EOB found for this claim.")
    else:
        parsed_eob_ui(parsed)

    st.write("---")

    # Load PDF
    st.subheader("📄 EOB PDF Document")
    pdf_bytes = get_eob_pdf(claim_id, token)
    display_pdf(pdf_bytes)

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "claim_overview"
