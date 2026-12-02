import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_payers(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/admin/payers", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_payer(name, phone, email, address, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }
    r = requests.post(f"{API_BASE}/admin/payers/create", headers=headers, json=payload)
    return r.status_code == 200


def toggle_payer_status(payer_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/admin/payers/toggle/{payer_id}", headers=headers)
    return r.status_code == 200


def payer_management_page(token):
    st.title("Admin — Payer Management")

    st.subheader("Create Payer")

    name = st.text_input("Payer Name")
    phone = st.text_input("Phone Number")
    email = st.text_input("Email")
    address = st.text_input("Address")

    if st.button("Create Payer"):
        if create_payer(name, phone, email, address, token):
            st.success("Payer created successfully.")
        else:
            st.error("Failed to create payer.")

    st.subheader("Existing Payers")

    payers = get_payers(token)

    if payers is None or len(payers) == 0:
        st.info("No payers found.")
        return

    for payer in payers:
        status_label = "Active" if payer["active"] else "Inactive"
        with st.expander(f"{payer['name']} — {status_label}"):
            st.write(f"**Phone:** {payer['phone']}")
            st.write(f"**Email:** {payer['email']}")
            st.write(f"**Address:** {payer['address']}")
            st.write(f"**Created At:** {payer['created_at']}")

            if st.button(f"Toggle Status (Payer {payer['id']})", key=f"toggle_{payer['id']}"):
                if toggle_payer_status(payer["id"], token):
                    st.success("Payer status updated.")
                else:
                    st.error("Failed to update payer status.")
