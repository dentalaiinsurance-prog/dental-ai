import streamlit as st
import requests

SEARCH_API = "http://localhost:8000/claims/search"
SUMMARY_API = "http://localhost:8000/claims/summary"


# ============================================================
# SEARCH CLAIMS
# ============================================================

def search_claims(clinic_id: str, claim_id=None, payer=None, status=None):
    params = {}

    if claim_id:
        params["claim_id"] = claim_id

    if payer:
        params["payer"] = payer

    if status:
        params["status"] = status

    try:
        response = requests.get(f"{SEARCH_API}/{clinic_id}", params=params)
        return response.json()
    except Exception:
        return {"status": "error", "results": [], "count": 0}


# ============================================================
# CLAIM SUMMARY
# ============================================================

def get_claim_summary(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{SUMMARY_API}/{clinic_id}/{claim_id}")
        return response.json()
    except Exception:
        return {"status": "error"}


# ============================================================
# PAGE UI
# ============================================================

st.title("🔎 Claim Search")
st.caption("Search claims by payer, status, or automation intelligence.")

clinic_id = st.text_input("Clinic ID", "clinic_001")

st.markdown("---")

# ============================================================
# SEARCH FILTERS
# ============================================================

st.subheader("🎛 Search Filters")

col1, col2, col3 = st.columns(3)

claim_id = col1.text_input("Claim ID (optional)")

payer = col2.text_input("Payer (optional)")

status = col3.selectbox(
    "Status",
    ["", "denial", "underpayment", "documentation", "appeal"]
)

if st.button("Search"):
    results = search_claims(clinic_id, claim_id, payer, status)
else:
    results = {"results": [], "count": 0}

st.markdown("---")

# ============================================================
# SEARCH RESULTS
# ============================================================

st.subheader("📄 Search Results")

if results["count"] == 0:
    st.info("No matching claims found.")
else:
    for event in results["results"]:
        with st.expander(f"{event['step']} — Claim {event['claim_id']}"):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# CLAIM SUMMARY PANEL
# ============================================================

st.subheader("📊 Claim Summary")

if claim_id:
    summary = get_claim_summary(clinic_id, claim_id)

    if summary.get("status") != "success":
        st.info("No summary available.")
    else:
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Denials", summary["denials"])
        col2.metric("Underpayments", summary["underpayments"])
        col3.metric("Doc Issues", summary["documentation_issues"])
        col4.metric("Appeal Ready", summary["appeal_ready"])

        st.markdown("### Claim Events")
        for event in summary["events"]:
            with st.expander(f"{event['step']} — Claim {event['claim_id']}"):
                st.json(event["result"])

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
