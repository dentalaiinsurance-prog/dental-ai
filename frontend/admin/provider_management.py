import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_providers(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/admin/providers", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def get_clinics(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/admin/clinics", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_provider(name, npi, specialty, clinic_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "name": name,
        "npi": npi,
        "specialty": specialty,
        "clinic_id": clinic_id
    }
    r = requests.post(f"{API_BASE}/admin/providers/create", headers=headers, json=payload)
    return r.status_code == 200


def toggle_provider_status(provider_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/admin/providers/toggle/{provider_id}", headers=headers)
    return r.status_code == 200


def provider_management_page(token):
    st.title("Admin — Provider Management")

    st.subheader("Create Provider")

    name = st.text_input("Provider Name")
    npi = st.text_input("NPI Number")
    specialty = st.text_input("Specialty")

    clinics = get_clinics(token)
    clinic_options = {c["name"]: c["id"] for c in clinics} if clinics else {}
    clinic_name = st.selectbox("Clinic", list(clinic_options.keys())) if clinic_options else None

    if st.button("Create Provider"):
        if clinic_name is None:
            st.error("No clinics available.")
        else:
            clinic_id = clinic_options[clinic_name]
            if create_provider(name, npi, specialty, clinic_id, token):
                st.success("Provider created successfully.")
            else:
                st.error("Failed to create provider.")

    st.subheader("Existing Providers")

    providers = get_providers(token)

    if providers is None or len(providers) == 0:
        st.info("No providers found.")
        return

    for provider in providers:
        status_label = "Active" if provider["active"] else "Inactive"
        with st.expander(f"{provider['name']} — {provider['specialty']} — {status_label}"):
            st.write(f"**NPI:** {provider['npi']}")
            st.write(f"**Clinic:** {provider.get('clinic_name', 'N/A')}")
            st.write(f"**Created At:** {provider['created_at']}")

            if st.button(f"Toggle Status (Provider {provider['id']})", key=f"toggle_{provider['id']}"):
                if toggle_provider_status(provider["id"], token):
                    st.success("Provider status updated.")
                else:
                    st.error("Failed to update provider status.")
