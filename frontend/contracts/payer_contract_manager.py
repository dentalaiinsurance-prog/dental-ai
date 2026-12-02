import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_contracts(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/contracts", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def save_contract(contract, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/contracts/save", json=contract, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def delete_contract(contract_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/contracts/{contract_id}", headers=headers)
    return r.status_code == 200

# -------------------------
# CONTRACT FORM
# -------------------------
def contract_form(existing=None):
    st.subheader("Contract Editor")

    contract = {}

    contract["id"] = existing.get("id") if existing else None

    contract["payer_name"] = st.text_input(
        "Payer Name",
        value=existing.get("payer_name", "") if existing else ""
    )

    contract["effective_date"] = st.date_input(
        "Effective Date",
        value=pd.to_datetime(existing.get("effective_date")).date()
        if existing and existing.get("effective_date")
        else None
    )

    contract["version"] = st.text_input(
        "Contract Version",
        value=existing.get("version", "") if existing else ""
    )

    st.write("### Fee Schedule")

    fee_data = existing.get("fee_schedule", []) if existing else []

    df = pd.DataFrame(fee_data, columns=["cdt_code", "allowed_amount"])

    edited_df = st.data_editor(
        df,
        num_rows="dynamic",
        key="fee_editor"
    )

    contract["fee_schedule"] = edited_df.to_dict(orient="records")

    if st.button("Save Contract"):
        return contract

    return None

# -------------------------
# MAIN PAGE
# -------------------------
def payer_contract_manager_page(token):
    st.title("📑 Payer Contract Manager")

    contracts = get_contracts(token)

    if contracts is None:
        st.error("Failed to load contracts.")
        return

    st.subheader("Existing Contracts")

    selected_contract = None

    for contract in contracts:
        payer = contract.get("payer_name", "")
        version = contract.get("version", "")
        effective = contract.get("effective_date", "")

        with st.expander(f"{payer} — v{version} — {effective}"):
            st.write(f"**Payer:** {payer}")
            st.write(f"**Version:** {version}")
            st.write(f"**Effective Date:** {effective}")

            fee_df = pd.DataFrame(contract.get("fee_schedule", []))
            st.dataframe(fee_df, use_container_width=True)

            if st.button(f"Edit Contract {contract.get('id')}", key=f"edit_{contract.get('id')}"):
                selected_contract = contract

            if st.button(f"Delete Contract {contract.get('id')}", key=f"delete_{contract.get('id')}"):
                if delete_contract(contract.get("id"), token):
                    st.success("Contract deleted.")
                    st.rerun()
                else:
                    st.error("Failed to delete contract.")

    st.write("---")

    st.subheader("Create or Edit Contract")

    contract_to_save = contract_form(existing=selected_contract)

    if contract_to_save:
        result = save_contract(contract_to_save, token)
        if result is None:
            st.error("Failed to save contract.")
        else:
            st.success("Contract saved successfully!")
            st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
