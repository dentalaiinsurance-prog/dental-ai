import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_clinics(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/admin/clinics", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_clinic(name, address, phone, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "name": name,
        "address": address,
        "phone": phone
    }
    r = requests.post(f"{API_BASE}/admin/clinics/create", headers=headers, json=payload)
    return r.status_code == 200


def toggle_clinic_status(clinic_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/admin/clinics/toggle/{clinic_id}", headers=headers)
    return r.status_code == 200


def clinic_management_page(token):
    st.title("Admin — Clinic Management")

    st.subheader("Create Clinic")

    name = st.text_input("Clinic Name")
    address = st.text_input("Address")
    phone = st.text_input("Phone Number")

    if st.button("Create Clinic"):
        if create_clinic(name, address, phone, token):
            st.success("Clinic created successfully.")
        else:
            st.error("Failed to create clinic.")

    st.subheader("Existing Clinics")

    clinics = get_clinics(token)

    if clinics is None or len(clinics) == 0:
        st.info("No clinics found.")
        return

    for clinic in clinics:
        status_label = "Active" if clinic["active"] else "Inactive"
        with st.expander(f"{clinic['name']} — {status_label}"):
            st.write(f"**Address:** {clinic['address']}")
            st.write(f"**Phone:** {clinic['phone']}")
            st.write(f"**Created At:** {clinic['created_at']}")

            if st.button(f"Toggle Status (Clinic {clinic['id']})", key=f"toggle_{clinic['id']}"):
                if toggle_clinic_status(clinic["id"], token):
                    st.success("Clinic status updated.")
                else:
                    st.error("Failed to update clinic status.")
