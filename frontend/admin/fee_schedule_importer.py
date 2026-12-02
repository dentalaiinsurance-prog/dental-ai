import streamlit as st
import pandas as pd
import requests

API_BASE = "http://localhost:8000"


def import_fee_schedule(plan_id, rows, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"plan_id": plan_id, "rows": rows}
    r = requests.post(f"{API_BASE}/admin/fee-schedule/import", headers=headers, json=payload)
    return r.status_code == 200


def fee_schedule_importer_page(token):
    st.title("Admin — Fee Schedule Importer")

    st.subheader("Upload CSV File")

    file = st.file_uploader("Upload Fee Schedule CSV", type=["csv"])

    if file is None:
        return

    df = pd.read_csv(file)

    st.subheader("Preview")
    st.dataframe(df.head())

    st.subheader("Column Mapping")

    code_col = st.selectbox("Procedure Code Column", df.columns)
    allowed_col = st.selectbox("Allowed Amount Column", df.columns)

    plan_id = st.text_input("Insurance Plan ID")

    if st.button("Import Fee Schedule"):
        rows = []
        for _, row in df.iterrows():
            rows.append({
                "code": str(row[code_col]),
                "allowed_amount": float(row[allowed_col])
            })

        if import_fee_schedule(plan_id, rows, token):
            st.success("Fee schedule imported successfully.")
        else:
            st.error("Failed to import fee schedule.")
