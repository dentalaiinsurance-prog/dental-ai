import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def upload_claim_file(file_bytes, filename, token):
    headers = {"Authorization": f"Bearer {token}"}
    files = {"file": (filename, file_bytes, "application/octet-stream")}
    r = requests.post(f"{API_BASE}/claims/upload", files=files, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def claim_upload_page(token):
    st.title("📤 Claim Upload")

    st.write("Upload a claim PDF, EOB, or image to automatically create a new claim.")

    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "jpg", "jpeg", "png"])

    if uploaded_file:
        st.info(f"Selected file: {uploaded_file.name}")

        if st.button("Upload & Process"):
            with st.spinner("Processing file..."):
                result = upload_claim_file(uploaded_file.read(), uploaded_file.name, token)

            if result is None:
                st.error("Upload failed.")
                return

            claim = result.get("claim", None)

            if not claim:
                st.error("No claim created from this file.")
                return

            st.success("Claim successfully created!")

            # Store claim in session and redirect
            st.session_state["claim"] = claim
            st.session_state["page"] = "Claim Overview"
            st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
