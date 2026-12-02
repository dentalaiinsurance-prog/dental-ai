import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"


def upload_eob(file):
    try:
        files = {"file": file}
        r = requests.post(f"{API_BASE}/eob/upload", files=files)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


def fetch_claim(claim_id):
    try:
        r = requests.get(f"{API_BASE}/claims/{claim_id}")
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


def show_pdf(file_bytes):
    base64_pdf = base64.b64encode(file_bytes).decode("utf-8")
    pdf_display = f"""
        <iframe
            src="data:application/pdf;base64,{base64_pdf}"
            width="100%"
            height="800px"
            style="border:none;"
        ></iframe>
    """
    st.markdown(pdf_display, unsafe_allow_html=True)


def eob_viewer_ui():
    st.title("📄 EOB Viewer")

    st.subheader("Upload EOB PDF")

    uploaded_file = st.file_uploader("Choose EOB PDF", type=["pdf", "png", "jpg", "jpeg"])

    if not uploaded_file:
        return

    file_bytes = uploaded_file.read()

    with st.spinner("Processing EOB…"):
        result = upload_eob(uploaded_file)

    if not result:
        st.error("Failed to process EOB.")
        return

    st.success("EOB processed successfully!")

    # -------------------------
    # PDF Viewer
    # -------------------------
    st.subheader("EOB PDF")
    show_pdf(file_bytes)

    # -------------------------
    # Parsed EOB Data
    # -------------------------
    parsed = result.get("parsed", {})
    st.subheader("Parsed EOB Data")

    st.json(parsed)

    # -------------------------
    # Claim Link
    # -------------------------
    claim_id = parsed.get("claim_id")
    if claim_id:
        st.subheader(f"Linked Claim: {claim_id}")

        claim = fetch_claim(claim_id)
        if claim:
            st.write("### Claim Details")
            st.json(claim)
        else:
            st.warning("Claim not found in system.")
    else:
        st.info("No claim ID detected in EOB.")


if __name__ == "__main__":
    eob_viewer_ui()
