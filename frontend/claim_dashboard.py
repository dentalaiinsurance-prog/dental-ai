import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.title("📄 Claims Dashboard")

try:
    response = requests.get(
        f"{BASE_URL}/claims/",
        timeout=30
    )

    if response.status_code != 200:
        st.error(f"Unable to load claims ({response.status_code})")
        st.stop()

    claims = response.json()

except Exception as e:
    st.error(f"Error loading claims: {str(e)}")
    st.stop()

if not claims:
    st.info("No claims found.")
    st.stop()

st.subheader("Claims")

st.table([
    {
        "ID": c["id"],
        "Claim ID": c["claim_id"],
        "Patient": c["patient_name"],
        "Carrier": c["carrier_id"]
    }
    for c in claims
])

claim_options = {
    f"{c['claim_id']} - {c['patient_name']}": c["claim_id"]
    for c in claims
}

selected = st.selectbox(
    "Select Claim",
    list(claim_options.keys())
)

if selected:

    claim_id = claim_options[selected]

    detail_response = requests.get(
        f"{BASE_URL}/claims/{claim_id}",
        timeout=30
    )

    if detail_response.status_code != 200:
        st.error("Unable to load claim details")
        st.stop()

    claim = detail_response.json()

    st.markdown("---")

    st.write(f"### Claim ID: {claim['claim_id']}")
    st.write(f"**Patient:** {claim['patient_name']}")
    st.write(f"**Carrier:** {claim['carrier_id']}")

    st.markdown("---")

    st.subheader("Services")

    services = claim.get("services", [])

    if not services:
        st.info("No services found.")
    else:

        st.table([
            {
                "Code": s["code"],
                "Fee": s["fee"],
                "Allowed": s["allowed_amount"],
                "Paid": s["paid_amount"]
            }
            for s in services
        ])

        total_fee = sum(s["fee"] or 0 for s in services)
        total_allowed = sum(s["allowed_amount"] or 0 for s in services)
        total_paid = sum(s["paid_amount"] or 0 for s in services)

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Fee", f"${total_fee:.2f}")
        col2.metric("Allowed", f"${total_allowed:.2f}")
        col3.metric("Paid", f"${total_paid:.2f}")