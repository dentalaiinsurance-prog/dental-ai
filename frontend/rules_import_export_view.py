import streamlit as st
import requests
import json

API_EXPORT = "http://localhost:8000/api/rules/export"
API_IMPORT = "http://localhost:8000/api/rules/import"


def show_rules_import_export_view():
    st.title("Rule Import / Export")

    # -----------------------------
    # Export Rules
    # -----------------------------
    st.subheader("Export Rules")

    if st.button("Download Rule Set"):
        resp = requests.get(API_EXPORT)
        if resp.status_code != 200:
            st.error("Backend error.")
        else:
            rules_json = json.dumps(resp.json(), indent=2)
            st.download_button(
                "Download rules.json",
                rules_json,
                file_name="rules.json",
                mime="application/json"
            )
            st.success("Rules exported.")

    # -----------------------------
    # Import Rules
    # -----------------------------
    st.subheader("Import Rules")

    uploaded = st.file_uploader("Upload rules.json", type=["json"])

    if uploaded and st.button("Import Rule Set"):
        files = {"file": uploaded}
        resp = requests.post(API_IMPORT, files=files)

        if resp.status_code != 200:
            st.error("Backend error.")
        else:
            data = resp.json()
            if "error" in data:
                st.error(data["error"])
            else:
                st.success(f"Imported {data['count']} rules successfully.")
