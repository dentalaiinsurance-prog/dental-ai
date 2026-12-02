import streamlit as st
import requests

from frontend.config import API_URL

API = API_URL

st.set_page_config(
    page_title="Claim Explorer",
    layout="wide"
)

st.title("Claim Explorer")

# ---------------------------------------------------------
# LOAD CLAIMS
# ---------------------------------------------------------

try:
    claims = requests.get(
        f"{API}/claims/"
    ).json()
except Exception:
    claims = []

if not claims:
    st.warning("No claims found.")
    st.stop()

claim_ids = [
    c["claim_id"]
    for c in claims
]

selected_claim = st.selectbox(
    "Select Claim",
    claim_ids
)

# ---------------------------------------------------------
# CLAIM DETAIL
# ---------------------------------------------------------

claim = requests.get(
    f"{API}/claims/{selected_claim}"
).json()

st.markdown("---")
st.subheader("Claim Information")

st.write(
    f"Claim ID: {claim['claim_id']}"
)

st.write(
    f"Patient: {claim['patient_name']}"
)

st.write(
    f"Carrier: {claim['carrier_id']}"
)

# ---------------------------------------------------------
# SERVICES
# ---------------------------------------------------------

st.markdown("---")
st.subheader("Services")

services = claim.get(
    "services",
    []
)

if services:

    st.dataframe([
        {
            "Code": s["code"],
            "Fee": s["fee"],
            "Allowed": s["allowed_amount"],
            "Paid": s["paid_amount"]
        }
        for s in services
    ])

else:
    st.info("No services found.")

# ---------------------------------------------------------
# UNDERPAYMENT
# ---------------------------------------------------------

st.markdown("---")
st.subheader("Underpayment")

try:
    underpayment = requests.get(
        f"{API}/underpayment/{selected_claim}"
    ).json()

    st.json(underpayment)

except Exception:
    st.info("No underpayment data.")

# ---------------------------------------------------------
# SUBMISSION STATUS
# ---------------------------------------------------------

st.markdown("---")
st.subheader("Submission Status")

try:
    submission = requests.get(
        f"{API}/submission/status/{selected_claim}"
    ).json()

    st.json(submission)

except Exception:
    st.info("No submission data.")

# ---------------------------------------------------------
# PAYER RESPONSE
# ---------------------------------------------------------

st.markdown("---")
st.subheader("Payer Response")

try:
    payer = requests.get(
        f"{API}/payer-response/{selected_claim}"
    ).json()

    st.json(payer)

except Exception:
    st.info("No payer response data.")