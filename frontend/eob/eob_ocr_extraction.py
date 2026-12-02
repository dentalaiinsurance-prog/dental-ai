import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"


def upload_eob_pdf(file_bytes, filename, token):
    headers = {"Authorization": f"Bearer {token}"}
    files = {
        "file": (filename, file_bytes, "application/pdf")
    }
    r = requests.post(f"{API_BASE}/eob/ocr/upload", headers=headers, files=files)
    return r.status_code == 200, r.json() if r.status_code == 200 else None


def extract_eob(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/eob/ocr/extract/{claim_id}", headers=headers)
    return r.status_code == 200, r.json() if r.status_code == 200 else None


def get_parsed_eob(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/eob/ocr/parsed/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def eob_ocr_extraction_page(token):
    st.title("🔍 EOB OCR Extraction")

    # -------------------------
    # Upload PDF
    # -------------------------
    st.subheader("Upload EOB PDF")

    file = st.file_uploader("Upload EOB PDF", type=["pdf"])

    if st.button("Upload PDF"):
        if file is None:
            st.error("Please upload a PDF.")
        else:
            ok, result = upload_eob_pdf(file.read(), file.name, token)
            if ok:
                st.success("PDF uploaded successfully.")
                st.write(f"**Claim ID Detected:** {result['claim_id']}")
                st.session_state["uploaded_claim_id"] = result["claim_id"]
            else:
                st.error("Failed to upload PDF.")

    st.write("---")

    # -------------------------
    # Extract OCR
    # -------------------------
    st.subheader("Run OCR Extraction")

    claim_id = st.text_input(
        "Claim ID (auto-filled if PDF contained claim number)",
        value=st.session_state.get("uploaded_claim_id", "")
    )

    if st.button("Extract EOB Data"):
        if not claim_id:
            st.error("Claim ID is required.")
        else:
            ok, result = extract_eob(claim_id, token)
            if ok:
                st.success("OCR extraction completed.")
                st.json(result)
            else:
                st.error("OCR extraction failed.")

    st.write("---")

    # -------------------------
    # Parsed EOB Data
    # -------------------------
    st.subheader("📄 Parsed EOB Data")

    if st.button("Load Parsed EOB"):
        if not claim_id:
            st.error("Claim ID required.")
        else:
            parsed = get_parsed_eob(claim_id, token)
            if parsed is None:
                st.error("No parsed EOB found.")
            else:
                st.success("Parsed EOB Loaded")

                st.write(f"**Claim ID:** {parsed['claim_id']}")
                st.write(f"**Payer:** {parsed['payer_name']}")
                st.write(f"**Processed Date:** {parsed['processed_date']}")

                st.write("---")
                st.subheader("Line Items")

                for line in parsed["lines"]:
                    with st.expander(
                        f"{line['code']} — Allowed ${line['allowed_amount']} — Paid ${line['paid_amount']}"
                    ):
                        st.write(f"**Fee:** ${line['fee']}")
                        st.write(f"**Allowed:** ${line['allowed_amount']}")
                        st.write(f"**Paid:** ${line['paid_amount']}")
                        st.write(f"**Patient Responsibility:** ${line['patient_responsibility']}")

                        if "adjustments" in line:
                            st.write("### Adjustments")
                            for adj in line["adjustments"]:
                                st.write(f"- {adj['reason']} — ${adj['amount']}")

                st.write("---")
                st.subheader("Raw OCR Text")
                st.text_area("OCR Output", parsed["raw_text"], height=300)
