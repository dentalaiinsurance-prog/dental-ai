import streamlit as st
import requests
import json

API_LIST = "http://localhost:8000/api/rules/version/list"
API_SAVE = "http://localhost:8000/api/rules/version/save"
API_RESTORE = "http://localhost:8000/api/rules/version/restore/"


def show_rules_versioning_view():
    st.title("Rule Versioning (History / Restore)")

    # -----------------------------
    # Save new version
    # -----------------------------
    if st.button("Save Current Rule Version"):
        resp = requests.post(API_SAVE)
        if resp.status_code == 200:
            st.success("Version saved.")
        else:
            st.error("Error saving version.")

    # -----------------------------
    # List versions
    # -----------------------------
    st.subheader("Saved Versions")

    resp = requests.get(API_LIST)
    if resp.status_code != 200:
        st.error("Backend error.")
        return

    versions = resp.json().get("versions", [])

    for v in versions:
        ts = v["timestamp"]
        with st.expander(f"Version {ts}"):
            st.json(v["rules"])

            if st.button(f"Restore {ts}", key=f"restore_{ts}"):
                r = requests.post(API_RESTORE + str(ts))
                if r.status_code == 200:
                    st.success(f"Restored version {ts}")
                    st.experimental_rerun()
                else:
                    st.error("Restore failed.")
