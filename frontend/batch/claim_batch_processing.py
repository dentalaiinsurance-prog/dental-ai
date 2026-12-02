import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def process_batch(files, token):
    headers = {"Authorization": f"Bearer {token}"}
    upload_files = [("files", (f.name, f.read(), "application/octet-stream")) for f in files]

    r = requests.post(f"{API_BASE}/claims/batch", files=upload_files, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# RESULT TABLE
# -------------------------
def batch_results_table(results):
    st.subheader("Batch Results")

    df = pd.DataFrame(results)

    st.dataframe(df, use_container_width=True)

    for item in results:
        claim_id = item.get("claim_id", "")
        status = item.get("status", "")
        message = item.get("message", "")

        with st.expander(f"Claim {claim_id} — {status}"):
            st.write(f"**Status:** {status}")
            st.write(f"**Message:** {message}")

            if st.button(f"Open Claim {claim_id}", key=f"open_{claim_id}"):
                st.session_state["claim"] = {"id": claim_id}
                st.session_state["page"] = "Claim Overview"
                st.rerun()

# -------------------------
# MAIN PAGE
# -------------------------
def claim_batch_processing_page(token):
    st.title("📦 Claim Batch Processing")

    st.write("Upload multiple claim PDFs, EOBs, or images to process them in bulk.")

    uploaded_files = st.file_uploader(
        "Choose multiple files",
        type=["pdf", "jpg", "jpeg", "png"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.info(f"{len(uploaded_files)} files selected.")

        if st.button("Process Batch"):
            with st.spinner("Processing batch..."):
                results = process_batch(uploaded_files, token)

            if results is None:
                st.error("Batch processing failed.")
                return

            st.success("Batch processing complete!")
            batch_results_table(results)

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
