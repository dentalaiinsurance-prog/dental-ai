import streamlit as st
import requests
import pandas as pd

API_URL = "http://localhost:8000/api/bulk/process"


def show_bulk_view():
    st.title("Bulk EOB Processing")

    uploaded_files = st.file_uploader(
        "Upload multiple EOB PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files and st.button("Process All"):
        with st.spinner("Processing all EOBs..."):
            files = [
                ("files", (f.name, f, "application/pdf"))
                for f in uploaded_files
            ]
            resp = requests.post(API_URL, files=files)

        if resp.status_code != 200:
            st.error("Backend error.")
            return

        data = resp.json()
        results = data.get("results", [])

        st.subheader("Batch Results")

        df = pd.DataFrame(results)
        st.dataframe(df, use_container_width=True)

        st.info("All processed claims are now available in the dashboard, search, history, and analytics.")
