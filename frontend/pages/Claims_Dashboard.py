import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

from frontend.config import API_URL

API = API_URL

st.set_page_config(
    page_title="Claims Dashboard",
    layout="wide"
)

st.title("📄 Claims Dashboard")

if "username" not in st.session_state:
    st.error("Please login first.")
    st.stop()

require_active_subscription()

# ---------------------------------------------------------
# LOAD CLAIMS
# ---------------------------------------------------------

try:

    response = requests.get(
        f"{API}/claims/",
        params={
            "username": st.session_state.get(
                "username"
            )
        },
        timeout=30
    )

    if response.status_code != 200:

        st.error(
            f"Unable to load claims ({response.status_code})"
        )

        st.stop()

    claims = response.json()

except Exception as e:

    st.error(
        f"Dashboard Error: {str(e)}"
    )

    st.stop()

# ---------------------------------------------------------
# EMPTY CLAIMS
# ---------------------------------------------------------

if not claims:

    st.warning(
        "No claims found in database."
    )

    st.info(
        "Claims will appear here after EOB processing creates a claim record."
    )

    st.stop()

# ---------------------------------------------------------
# TABLE
# ---------------------------------------------------------

rows = []

for claim in claims:

    claim_id = claim.get(
        "claim_id",
        "Unknown"
    )

    patient = claim.get(
        "patient_name",
        "Unknown"
    )

    carrier = claim.get(
        "carrier_id",
        "Unknown"
    )

    submission_status = "N/A"

    try:

        r = requests.get(
            f"{API}/submission/status/{claim_id}",
            params={
                "username": st.session_state.get(
                    "username"
                )
            },
            timeout=5
        )

        if r.status_code == 200:

            submission_status = (
                r.json().get(
                    "status",
                    "N/A"
                )
            )

    except Exception:
        pass

    payer_status = "N/A"

    try:

        r = requests.get(
            f"{API}/payer-response/{claim_id}",
            timeout=5
        )

        if r.status_code == 200:

            payer_status = (
                r.json().get(
                    "status",
                    "N/A"
                )
            )

    except Exception:
        pass

    rows.append(
        {
            "Claim ID": claim_id,
            "Patient": patient,
            "Carrier": carrier,
            "Submission": submission_status,
            "Payer": payer_status
        }
    )

st.subheader("Claims")

st.dataframe(
    rows,
    use_container_width=True
)

# ---------------------------------------------------------
# CLAIM SELECTOR
# ---------------------------------------------------------

claim_ids = [
    c.get("claim_id")
    for c in claims
]

selected = st.selectbox(
    "Select Claim",
    claim_ids
)

if not selected:
    st.stop()

# ---------------------------------------------------------
# CLAIM DETAILS
# ---------------------------------------------------------

try:

    response = requests.get(
        f"{API}/claims/{selected}",
        params={
            "username": st.session_state.get(
                "username"
            )
        },
        timeout=30
    )

    if response.status_code != 200:

        st.warning(
            "Unable to load claim details."
        )

        st.stop()

    claim = response.json()

except Exception as e:

    st.error(str(e))

    st.stop()

st.markdown("---")

st.subheader("Claim Detail")

st.write(
    f"**Claim ID:** {claim.get('claim_id')}"
)

st.write(
    f"**Patient:** {claim.get('patient_name')}"
)

st.write(
    f"**Carrier:** {claim.get('carrier_id')}"
)

# ---------------------------------------------------------
# SERVICES
# ---------------------------------------------------------

services = claim.get(
    "services",
    []
)

st.markdown("---")

st.subheader("Services")

if not services:

    st.info(
        "No services attached to this claim."
    )

else:

    st.dataframe(
        services,
        use_container_width=True
    )

# ---------------------------------------------------------
# SUBMISSION STATUS
# ---------------------------------------------------------

st.markdown("---")

st.subheader("Submission Status")

try:

    response = requests.get(
        f"{API}/submission/status/{selected}",
        params={
            "username": st.session_state.get(
                "username"
            )
        },
        timeout=10
    )

    if response.status_code == 200:

        st.json(
            response.json()
        )

except Exception:

    st.info(
        "No submission record."
    )

# ---------------------------------------------------------
# PAYER RESPONSE
# ---------------------------------------------------------

st.markdown("---")

st.subheader("Payer Response")

try:

    response = requests.get(
        f"{API}/payer-response/{selected}",
        timeout=10
    )

    if response.status_code == 200:

        st.json(
            response.json()
        )

except Exception:

    st.info(
        "No payer response record."
    )