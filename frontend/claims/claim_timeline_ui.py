import streamlit as st
import requests
from datetime import datetime

API_BASE = "http://localhost:8000"


def fetch_claim_list():
    try:
        r = requests.get(f"{API_BASE}/claims/all")
        if r.status_code != 200:
            return []
        return r.json()
    except Exception:
        return []


def fetch_claim(claim_id: str):
    try:
        r = requests.get(f"{API_BASE}/claims/{claim_id}")
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


def claim_timeline_ui():
    st.title("🗓 Claim Timeline")

    # -------------------------
    # Claim selector
    # -------------------------
    claims = fetch_claim_list()
    claim_ids = [c["claim_id"] for c in claims] if claims else []

    if not claim_ids:
        st.info("No claims found.")
        return

    selected_claim = st.selectbox("Select Claim ID", claim_ids)

    if not selected_claim:
        return

    claim = fetch_claim(selected_claim)
    if not claim:
        st.error("Unable to fetch claim details.")
        return

    st.write(f"### Claim ID: {claim['claim_id']}")
    st.write(f"**Patient ID:** {claim.get('patient_id')}")
    st.write(f"**Provider ID:** {claim.get('provider_id')}")
    st.write(f"**Carrier ID:** {claim.get('carrier_id')}")
    st.write(f"**Claim Date of Service:** {claim.get('date_of_service')}")

    services = claim.get("services", [])
    if not services:
        st.info("No services found for this claim.")
        return

    # -------------------------
    # Build timeline data
    # -------------------------
    st.subheader("Service Timeline")

    # Sort by date_of_service if present
    def parse_date(d):
        if not d:
            return None
        try:
            return datetime.fromisoformat(d)
        except Exception:
            return None

    services_sorted = sorted(
        services,
        key=lambda s: parse_date(s.get("date_of_service")) or datetime.min
    )

    for s in services_sorted:
        date_str = s.get("date_of_service") or "No date"
        proc = s.get("procedure_code")
        fee = s.get("fee")
        allowed = s.get("allowed_amount")
        paid = s.get("paid_amount")

        with st.expander(f"📅 {date_str} — {proc}"):
            st.write(f"**Procedure:** {proc}")
            st.write(f"**Description:** {s.get('description')}")
            st.write(f"**Tooth:** {s.get('tooth')}")
            st.write(f"**Surface:** {s.get('surface')}")
            st.write(f"**Fee:** ${fee}" if fee is not None else "**Fee:** N/A")
            st.write(f"**Allowed:** ${allowed}" if allowed is not None else "**Allowed:** N/A")
            st.write(f"**Paid:** ${paid}" if paid is not None else "**Paid:** N/A")


if __name__ == "__main__":
    claim_timeline_ui()
