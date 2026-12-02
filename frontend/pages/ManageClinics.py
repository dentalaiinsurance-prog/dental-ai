import streamlit as st
import requests

from frontend.config import API_URL

API = f"{API_URL}/clinics"

st.set_page_config(
    page_title="Manage Clinics",
    layout="wide"
)

st.title("Manage Clinics")

# ---------------------------------------------------------
# CREATE CLINIC
# ---------------------------------------------------------

st.subheader("Create Clinic")

name = st.text_input("Clinic Name")
address = st.text_input("Address")
phone = st.text_input("Phone")
email = st.text_input("Email")

if st.button("Create Clinic"):

    payload = {
        "name": name,
        "address": address,
        "phone": phone,
        "email": email
    }

    try:
        response = requests.post(
            API,
            json=payload
        )

        st.json(response.json())

    except Exception as e:
        st.error(str(e))

st.markdown("---")

# ---------------------------------------------------------
# LIST CLINICS
# ---------------------------------------------------------

st.subheader("Current Clinics")

try:

    response = requests.get(API)

    clinics = response.json()

    if clinics:

        st.dataframe(clinics)

    else:

        st.info("No clinics found.")

except Exception as e:

    st.error(str(e))

st.markdown("---")

# ---------------------------------------------------------
# DELETE CLINIC
# ---------------------------------------------------------

st.subheader("Delete Clinic")

try:

    response = requests.get(API)

    clinics = response.json()

    if clinics:

        clinic_map = {
            f"{c['id']} - {c['name']}": c["id"]
            for c in clinics
        }

        selected = st.selectbox(
            "Select Clinic",
            list(clinic_map.keys())
        )

        if st.button("Delete Clinic"):

            clinic_id = clinic_map[selected]

            delete_response = requests.delete(
                f"{API}/{clinic_id}"
            )

            st.json(delete_response.json())

except Exception as e:

    st.error(str(e))