import streamlit as st
import requests
import base64
from datetime import datetime

API_BASE = "http://localhost:8000"

def current_username():
    return st.session_state.get("username", "")


# ---------------------------------------------------------
# Backend helpers
# ---------------------------------------------------------

def fetch_claim_list():
    try:
        r = requests.get(
            f"{API_BASE}/claims/",
            params={
                "username": current_username()
            }
        )

        if r.status_code != 200:
            return []

        return r.json()

    except Exception:
        return []


def fetch_claim(claim_id):
    try:
        r = requests.get(
            f"{API_BASE}/claims/{claim_id}",
            params={
                "username": current_username()
            }
        )

        if r.status_code != 200:
            return None

        return r.json()

    except Exception:
        return None


def fetch_underpayment(claim_id):
    try:
        r = requests.get(
            f"{API_BASE}/underpayment/{claim_id}",
            params={
                "username": current_username()
            }
        )

        if r.status_code != 200:
            return None

        return r.json()

    except Exception:
        return None


def fetch_denial_prediction(claim_id):
    try:
        r = requests.get(
            f"{API_BASE}/denial/{claim_id}",
            params={
                "username": current_username()
            }
        )

        if r.status_code != 200:
            return None

        return r.json()

    except Exception:
        return None


def upload_eob(file):
    try:
        files = {
            "file": file
        }

        r = requests.post(
            f"{API_BASE}/eob/upload",
            params={
                "username": current_username()
            },
            files=files
        )

        if r.status_code != 200:
            return None

        return r.json()

    except Exception:
        return None


def show_pdf(file_bytes):
    base64_pdf = base64.b64encode(file_bytes).decode("utf-8")
    pdf_display = f"""
        <iframe
            src="data:application/pdf;base64,{base64_pdf}"
            width="100%"
            height="800px"
            style="border:none;"
        ></iframe>
    """
    st.markdown(pdf_display, unsafe_allow_html=True)


# ---------------------------------------------------------
# Claim Dashboard UI
# ---------------------------------------------------------

def claim_dashboard_ui():
    st.title("Claim Dashboard")

    claims = fetch_claim_list()
    claim_ids = [c["claim_id"] for c in claims]

    if not claim_ids:
        st.info("No claims found.")
        return

    selected_claim = st.selectbox("Select Claim", claim_ids)
    claim = fetch_claim(selected_claim)

    if not claim:
        st.error("Unable to fetch claim.")
        return

    st.write(f"### Claim ID: {claim['claim_id']}")

    services = claim.get("services", [])

    total_fee = sum((s.get("fee") or 0) for s in services)
    total_allowed = sum((s.get("allowed_amount") or 0) for s in services)
    total_paid = sum((s.get("paid_amount") or 0) for s in services)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Fee", f"${total_fee:.2f}")
    col2.metric("Allowed", f"${total_allowed:.2f}")
    col3.metric("Paid", f"${total_paid:.2f}")

    st.subheader("Underpayment Summary")

    under = fetch_underpayment(selected_claim)

    if under:

        results = under.get("underpaid_services", [])

        total_diff = under.get("total_underpaid", 0)

        if total_diff > 0:
            st.error(f"⚠ Underpaid by ${total_diff:.2f}")
        else:
            st.success("🟢 No underpayment detected.")

        st.dataframe([
            {
                "Procedure": r["code"],
                "Allowed": r["allowed_amount"],
                "Paid": r["paid_amount"],
                "Underpaid": r["underpaid_amount"]
            }
            for r in results
        ])

    else:
        st.info("No underpayment data available.")

    st.subheader("Timeline Preview")
    def parse_date(d):
        try:
            return datetime.fromisoformat(d)
        except:
            return None

    services_sorted = sorted(
        services,
        key=lambda s: parse_date(
            s.get("date_of_service")
        ) or datetime.min
    )

    for s in services_sorted:
        st.write(
            f"📅 {s.get('date_of_service')} — "
            f"{s.get('procedure_code')} "
            f"(${s.get('fee')})"
        )


# ---------------------------------------------------------
# Claim Timeline UI
# ---------------------------------------------------------

def claim_timeline_ui():
    st.title("Claim Timeline")

    claims = fetch_claim_list()
    claim_ids = [c["claim_id"] for c in claims]

    if not claim_ids:
        st.info("No claims found.")
        return

    selected_claim = st.selectbox("Select Claim", claim_ids)
    claim = fetch_claim(selected_claim)

    if not claim:
        st.error("Unable to fetch claim.")
        return

    st.write(f"### Claim ID: {claim['claim_id']}")

    services = claim.get("services", [])

    def parse_date(d):
        try:
            return datetime.fromisoformat(d)
        except:
            return None

    services_sorted = sorted(
        services,
        key=lambda s: parse_date(s.get("date_of_service")) or datetime.min
    )

    for s in services_sorted:
        with st.expander(f"ðŸ“… {s.get('date_of_service')} â€” {s.get('procedure_code')}"):
            st.write(s)


# ---------------------------------------------------------
# Underpayment Review UI
# ---------------------------------------------------------

def underpayment_ui():
    st.title("âš ï¸ Underpayment Review")

    claims = fetch_claim_list()
    claim_ids = [c["claim_id"] for c in claims]

    if not claim_ids:
        st.info("No claims found.")
        return

    selected_claim = st.selectbox("Select Claim", claim_ids)
    data = fetch_underpayment(selected_claim)

    if not data:
        st.error("Unable to fetch underpayment data.")
        return

    st.write(f"### Claim ID: {data['claim_id']}")

    results = data["underpayment_results"]

    st.dataframe([
        {
            "Procedure": r["procedure_code"],
            "Expected": r["expected"],
            "Paid": r["paid"],
            "Difference": r["difference"],
            "Underpaid": "Yes" if r["is_underpaid"] else "No"
        }
        for r in results
    ])

    total_expected = sum(r["expected"] for r in results)
    total_paid = sum(r["paid"] for r in results)
    total_diff = total_expected - total_paid

    st.metric("Total Expected", f"${total_expected:.2f}")
    st.metric("Total Paid", f"${total_paid:.2f}")
    st.metric("Difference", f"${total_diff:.2f}")

    if total_diff > 0:
        st.error(f"âš ï¸ Underpaid by ${total_diff:.2f}")
    else:
        st.success("ðŸŸ¢ No underpayment detected.")


# ---------------------------------------------------------
# Denial Prediction UI
# ---------------------------------------------------------

def denial_prediction_ui():
    st.title("Denial Prediction")

    claims = fetch_claim_list()
    claim_ids = [c["claim_id"] for c in claims]

    if not claim_ids:
        st.info("No claims found.")
        return

    selected_claim = st.selectbox("Select Claim", claim_ids)
    result = fetch_denial_prediction(selected_claim)

    if not result:
        st.error("Unable to fetch denial prediction.")
        return

    st.write(f"### Claim ID: {result['claim_id']}")

    st.metric("Risk Score", f"{result['risk_score']:.2f}")
    st.metric("Risk Level", result["risk_level"])

    st.write("**Notes:**")
    st.write(result["notes"])


# ---------------------------------------------------------
# EOB Viewer UI
# ---------------------------------------------------------

def eob_viewer_ui():
    st.title("EOB Viewer")

    uploaded_file = st.file_uploader("Upload EOB PDF", type=["pdf", "png", "jpg", "jpeg"])

    if not uploaded_file:
        return

    file_bytes = uploaded_file.read()

    with st.spinner("Processing EOBâ€¦"):
        result = upload_eob(uploaded_file)

    if not result:
        st.error("Failed to process EOB.")
        return

    st.success("EOB processed successfully!")

    st.subheader("EOB PDF")
    show_pdf(file_bytes)

    parsed = result.get("parsed", {})
    st.subheader("Parsed EOB Data")
    st.json(parsed)

    claim_id = parsed.get("claim_id")
    if claim_id:
        st.subheader(f"Linked Claim: {claim_id}")
        claim = fetch_claim(claim_id)
        if claim:
            st.json(claim)
        else:
            st.warning("Claim not found.")


# ---------------------------------------------------------
# Main Navigation
# ---------------------------------------------------------

def main():
    st.sidebar.title("Dental AI Navigation")

    page = st.sidebar.selectbox(
        "Choose a page",
        [
            "Claim Dashboard",
            "Claim Timeline",
            "Underpayment Review",
            "Denial Prediction",
            "EOB Viewer"
        ]
    )

    if page == "Claim Dashboard":
        claim_dashboard_ui()
    elif page == "Claim Timeline":
        claim_timeline_ui()
    elif page == "Underpayment Review":
        underpayment_ui()
    elif page == "Denial Prediction":
        denial_prediction_ui()
    elif page == "EOB Viewer":
        eob_viewer_ui()


if __name__ == "__main__":
    main()

