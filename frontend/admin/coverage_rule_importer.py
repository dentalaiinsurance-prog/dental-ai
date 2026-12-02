import streamlit as st
import pandas as pd
import requests

API_BASE = "http://localhost:8000"


def import_coverage_rules(plan_id, rows, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"plan_id": plan_id, "rows": rows}
    r = requests.post(f"{API_BASE}/admin/coverage-rules/import", headers=headers, json=payload)
    return r.status_code == 200


def coverage_rule_importer_page(token):
    st.title("Admin — Coverage Rule Bulk Importer")

    st.subheader("Upload CSV File")

    file = st.file_uploader("Upload Coverage Rules CSV", type=["csv"])

    if file is None:
        return

    df = pd.read_csv(file)

    st.subheader("Preview")
    st.dataframe(df.head())

    st.subheader("Column Mapping")

    code_col = st.selectbox("Procedure Code Column", df.columns)
    desc_col = st.selectbox("Coverage Description Column", df.columns)

    plan_id = st.text_input("Insurance Plan ID")

    if st.button("Import Coverage Rules"):
        rows = []
        for _, row in df.iterrows():
            rows.append({
                "code": str(row[code_col]),
                "description": str(row[desc_col])
            })

        if import_coverage_rules(plan_id, rows, token):
            st.success("Coverage rules imported successfully.")
        else:
            st.error("Failed to import coverage rules.")
