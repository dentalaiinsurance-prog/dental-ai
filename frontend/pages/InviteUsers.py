import streamlit as st
import requests

from frontend.config import API_URL

CLINIC_API = f"{API_URL}/clinics"

st.set_page_config(
    page_title="Invite Users",
    layout="wide"
)

st.title("Invite Users")

# ---------------------------------------------------------
# LOAD CLINICS
# ---------------------------------------------------------

try:
    clinics = requests.get(
        CLINIC_API
    ).json()
except:
    clinics = []

clinic_names = []

for clinic in clinics:
    clinic_names.append(
        clinic["name"]
    )

# ---------------------------------------------------------
# INVITE USER
# ---------------------------------------------------------

st.subheader("Create User")

email = st.text_input(
    "Email"
)

role = st.selectbox(
    "Role",
    [
        "doctor",
        "biller",
        "clinic_admin",
        "front_desk",
        "dso_owner"
    ]
)

clinic = st.selectbox(
    "Clinic",
    clinic_names if clinic_names else ["No Clinics"]
)

if st.button("Invite User"):

    st.success(
        f"User {email} invited"
    )

    st.json(
        {
            "email": email,
            "role": role,
            "clinic": clinic
        }
    )

st.markdown("---")

# ---------------------------------------------------------
# USER PREVIEW
# ---------------------------------------------------------

st.subheader("Roles")

st.write("doctor")
st.write("biller")
st.write("clinic_admin")
st.write("front_desk")
st.write("dso_owner")