import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def fetch_underpayment(claim_id):
    try:
        r = requests.get(f"{API_BASE}/underpayment/{claim_id}")
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


def fetch_claim_list():
    try:
        r = requests.get(f"{API_BASE}/claims/all")
        if r.status_code != 200:
            return []
        return r.json()
    except Exception:
        return []


def underpayment_ui():
    st.title("⚠️ Underpayment Review")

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
    # Fetch Underpayment Data
    # -------------------------
    data = fetch_underpayment(selected_claim)

    if not data:
        st.error("Unable to fetch underpayment data.")
        return

    st.write(f"### Claim ID: {data['claim_id']}")

    results = data["underpayment_results"]

    # -------------------------
    # Summary Table
    # -------------------------
    st.subheader("Underpayment Summary")

    summary_rows = []
    for r in results:
        summary_rows.append({
            "Procedure": r["procedure_code"],
            "Expected": r["expected"],
            "Paid": r["paid"],
            "Difference": r["difference"],
            "Underpaid": "Yes" if r["is_underpaid"] else "No"
        })

    st.dataframe(summary_rows)

    # -------------------------
    # Line-Level Details
    # -------------------------
    st.subheader("Line-Level Details")

    for r in results:
        color = "🔴" if r["is_underpaid"] else "🟢"
        with st.expander(f"{color} {r['procedure_code']} — Difference: ${r['difference']}"):
            st.write(f"**Expected:** ${r['expected']}")
            st.write(f"**Paid:** ${r['paid']}")
            st.write(f"**Difference:** ${r['difference']}")
            st.write(f"**Underpaid:** {'Yes' if r['is_underpaid'] else 'No'}")
            st.write(f"**Reason:** {r['reason']}")

    # -------------------------
    # Totals
    # -------------------------
    st.subheader("Totals")

    total_expected = sum(r["expected"] for r in results)
    total_paid = sum(r["paid"] for r in results)
    total_diff = total_expected - total_paid

    st.metric("Total Expected", f"${total_expected:.2f}")
    st.metric("Total Paid", f"${total_paid:.2f}")
    st.metric("Total Difference", f"${total_diff:.2f}")

    if total_diff > 0:
        st.error(f"⚠️ Claim Underpaid by ${total_diff:.2f}")
    else:
        st.success("🟢 No underpayment detected.")


if __name__ == "__main__":
    underpayment_ui()
