import streamlit as st
import pandas as pd
from api import get_contracts, save_contract, delete_contract

def render():
    st.title("📑 Payer Contract Manager")

    st.write("Manage payer fee schedules, allowed amounts, and contract versions.")

    # -------------------------
    # Load Contracts
    # -------------------------
    contracts = get_contracts()

    selected_contract = None

    st.subheader("Existing Contracts")

    if not contracts:
        st.info("No contracts found.")
    else:
        for c in contracts:
            payer = c.get("payer_name", "")
            version = c.get("version", "")
            effective = c.get("effective_date", "")

            with st.expander(f"{payer} — v{version} — {effective}"):
                st.write(f"**Payer:** {payer}")
                st.write(f"**Version:** {version}")
                st.write(f"**Effective Date:** {effective}")

                fee_df = pd.DataFrame(c.get("fee_schedule", []))
                st.dataframe(fee_df, use_container_width=True)

                if st.button(f"Edit Contract {c.get('id')}", key=f"edit_{c.get('id')}"):
                    selected_contract = c

                if st.button(f"Delete Contract {c.get('id')}", key=f"delete_{c.get('id')}"):
                    delete_contract(c.get("id"))
                    st.success("Contract deleted.")
                    st.rerun()

    st.write("---")

    # -------------------------
    # Contract Editor
    # -------------------------
    st.subheader("Create or Edit Contract")

    existing = selected_contract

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
        result = save_contract(contract)
        if "error" in result:
            st.error(result["error"])
        else:
            st.success("Contract saved successfully!")
            st.rerun()
