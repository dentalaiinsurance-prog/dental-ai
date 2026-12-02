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


def fetch_claim(claim_id):
    try:
        r = requests.get(f"{API_BASE}/claims/{claim_id}")
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


def fetch_underpayment(claim_id):
    try:
        r = requests.get(f"{API_BASE}/underpayment/{claim_id}")
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


def claim_dashboard_ui():
    st.title("📊 Claim Dashboard")

    # -------------------------
    # Claim Selector
    # -------------------------
    st.subheader("Select Claim")

    claims = fetch_claim_list()
    claim_ids = [c["claim_id"] for c in claims] if claims else []

    if not claim_ids:
        st.info("No claims found.")
        return

    selected_claim = st.selectbox("Claim ID", claim_ids)

    if not selected_claim:
        return

    # -------------------------
    # Fetch Claim Data
    # -------------------------
    claim = fetch_claim(selected_claim)
    if not claim:
        st.error("Unable to fetch claim details.")
        return

    st.write(f"### Claim ID: {claim['claim_id']}")

    # -------------------------
    # Claim Summary
    # -------------------------
    st.subheader("Claim Summary")

    services = claim.get("services", [])

    total_fee = sum(s.get("fee", 0) or 0 for s in services)
    total_allowed = sum(s.get("allowed_amount", 0) or 0 for s in services)
    total_paid = sum(s.get("paid_amount", 0) or 0 for s in services)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Fee", f"${total_fee:.2f}")
    col2.metric("Allowed Amount", f"${total_allowed:.2f}")
    col3.metric("Paid Amount", f"${total_paid:.2f}")

    # -------------------------
    # Underpayment Summary
    # -------------------------
    st.subheader("Underpayment Summary")

    under = fetch_underpayment(selected_claim)
    if under:
        results = under["underpayment_results"]
        total_diff = sum(r["difference"] for r in results)

        if total_diff > 0:
            st.error(f"⚠️ Underpaid by ${total_diff:.2f}")
        else:
            st.success("🟢 No underpayment detected.")

        # Show table
        table_rows = []
        for r in results:
            table_rows.append({
                "Procedure": r["procedure_code"],
                "Expected": r["expected"],
                "Paid": r["paid"],
                "Difference": r["difference"],
                "Underpaid": "Yes" if r["is_underpaid"] else "No"
            })

        st.dataframe(table_rows)
    else:
        st.info("No underpayment data available.")

    # -------------------------
    # Timeline Preview
    # -------------------------
    st.subheader("Timeline Preview")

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

        st.write(f"📅 **{date_str}** — {proc} (${fee})")


if __name__ == "__main__":
    claim_dashboard_ui()
