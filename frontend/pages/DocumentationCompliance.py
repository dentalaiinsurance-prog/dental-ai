import streamlit as st
import requests

EVENT_API = "http://localhost:8000/events"
ANALYTICS_API = "http://localhost:8000/analytics"


# ============================================================
# LOAD EVENTS (documentation gaps)
# ============================================================

def load_events(clinic_id: str):
    try:
        response = requests.get(f"{EVENT_API}/{clinic_id}")
        return response.json().get("events", [])
    except Exception:
        return []


# ============================================================
# LOAD ANALYTICS (payer-level)
# ============================================================

def load_denials():
    try:
        response = requests.get(f"{ANALYTICS_API}/denials")
        return response.json().get("summary", {})
    except Exception:
        return {}

def load_underpayments():
    try:
        response = requests.get(f"{ANALYTICS_API}/underpayments")
        return response.json().get("summary", {})
    except Exception:
        return {}


# ============================================================
# PAGE UI
# ============================================================

st.title("📄 Documentation Compliance Dashboard")
st.caption("Identify missing documentation, payer-specific gaps, and compliance risks.")

clinic_id = st.text_input("Clinic ID", "clinic_001")

st.markdown("---")

# ============================================================
# LOAD DATA
# ============================================================

events = load_events(clinic_id)
denials = load_denials()
underpayments = load_underpayments()

# ============================================================
# FILTER DOCUMENTATION EVENTS
# ============================================================

documentation_events = [
    e for e in events
    if "documentation" in e["step"].lower()
    or "missing" in e["step"].lower()
    or "required" in e["step"].lower()
    or "attachment" in e["step"].lower()
]

# ============================================================
# SUMMARY METRICS
# ============================================================

st.subheader("📊 Compliance Summary")

total_doc_issues = len(documentation_events)

# Documentation score (simple heuristic)
if total_doc_issues == 0:
    doc_score = 100
elif total_doc_issues < 5:
    doc_score = 85
elif total_doc_issues < 10:
    doc_score = 70
else:
    doc_score = 50

col1, col2 = st.columns(2)

col1.metric("Documentation Issues", total_doc_issues)
col2.metric("Compliance Score", f"{doc_score}/100")

st.markdown("---")

# ============================================================
# DOCUMENTATION ISSUE LIST
# ============================================================

st.subheader("📂 Documentation Issues")

if not documentation_events:
    st.info("No documentation issues detected.")
else:
    for event in documentation_events:
        with st.expander(f"{event['step']} — Claim {event['claim_id']}"):
            st.json(event["result"])

st.markdown("---")

# ============================================================
# PAYER-SPECIFIC DOCUMENTATION FAILURES
# ============================================================

st.subheader("🏦 Payer Documentation Failures")

payer_doc_failures = {}

for event in documentation_events:
    payer = event["step"].split("_")[0].upper()
    payer_doc_failures[payer] = payer_doc_failures.get(payer, 0) + 1

if not payer_doc_failures:
    st.info("No payer-specific documentation failures.")
else:
    for payer, count in payer_doc_failures.items():
        st.write(f"- **{payer}**: {count} documentation issues")

st.markdown("---")

# ============================================================
# DOCUMENTATION INSIGHTS
# ============================================================

st.subheader("🧠 Compliance Insights")

insights = []

if total_doc_issues == 0:
    insights.append("All claims appear fully documented — excellent compliance.")
elif total_doc_issues < 5:
    insights.append("Minor documentation gaps detected — review recurring patterns.")
elif total_doc_issues < 10:
    insights.append("Moderate documentation issues — consider automation for missing attachments.")
else:
    insights.append("High documentation failure rate — significant compliance risk.")

if payer_doc_failures:
    worst_payer = max(payer_doc_failures, key=payer_doc_failures.get)
    insights.append(f"{worst_payer} shows the highest documentation failure rate — review payer-specific requirements.")

if not insights:
    st.info("No compliance insights available.")
else:
    for insight in insights:
        st.write(f"- {insight}")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
