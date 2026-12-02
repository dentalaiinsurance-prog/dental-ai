import streamlit as st
import requests

EVENT_API = "http://localhost:8000/events"
ATTACH_API = "http://localhost:8000/claim-attachments"
METADATA_API = "http://localhost:8000/claim-metadata"
ANALYTICS_API = "http://localhost:8000/analytics"


# ============================================================
# LOAD CLINIC EVENTS
# ============================================================

def load_clinic_events(clinic_id: str):
    try:
        response = requests.get(f"{EVENT_API}/{clinic_id}")
        return response.json().get("events", [])
    except Exception:
        return []


# ============================================================
# LOAD CLAIM METADATA
# ============================================================

def load_clinic_claims(clinic_id: str):
    try:
        response = requests.get(f"{METADATA_API}/{clinic_id}")
        return response.json().get("metadata", {})
    except Exception:
        return {}


# ============================================================
# LOAD ATTACHMENTS
# ============================================================

def list_attachments(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{ATTACH_API}/{clinic_id}/{claim_id}")
        return response.json().get("attachments", [])
    except Exception:
        return []


# ============================================================
# PAGE UI
# ============================================================

st.title("📂 DSO Documentation Dashboard")
st.caption("Documentation compliance, failures, gaps, and risk across all clinics.")

clinic_list_text = st.text_area(
    "Enter clinic IDs (one per line)",
    "clinic_001\nclinic_002\nclinic_003"
)

clinic_ids = [c.strip() for c in clinic_list_text.split("\n") if c.strip()]

st.markdown("---")

# ============================================================
# GLOBAL DOCUMENTATION ANALYSIS
# ============================================================

total_doc_failures = 0
payer_doc_failures = {}
clinic_doc_failures = {}

for clinic_id in clinic_ids:
    events = load_clinic_events(clinic_id)
    clinic_fail_count = 0

    for event in events:
        step = event["step"].lower()
        payer = event["step"].split("_")[0].upper()

        if (
            "documentation" in step
            or "missing" in step
            or "required" in step
        ):
            total_doc_failures += 1
            clinic_fail_count += 1
            payer_doc_failures[payer] = payer_doc_failures.get(payer, 0) + 1

    clinic_doc_failures[clinic_id] = clinic_fail_count

# Documentation compliance score (simple heuristic)
if total_doc_failures == 0:
    compliance_score = 95
elif total_doc_failures < 25:
    compliance_score = 80
elif total_doc_failures < 75:
    compliance_score = 60
else:
    compliance_score = 40

# ============================================================
# SUMMARY PANEL
# ============================================================

st.subheader("📊 DSO Documentation KPIs")

col1, col2 = st.columns(2)

col1.metric("Documentation Failures", total_doc_failures)
col2.metric("Compliance Score", f"{compliance_score}/100")

st.markdown("---")

# ============================================================
# CLINIC DOCUMENTATION COMPARISON
# ============================================================

st.subheader("🏥 Clinic Documentation Comparison")

clinic_rows = []

for clinic_id in clinic_ids:
    clinic_rows.append({
        "Clinic": clinic_id,
        "Documentation Failures": clinic_doc_failures.get(clinic_id, 0)
    })

st.dataframe(clinic_rows)

st.markdown("---")

# ============================================================
# PAYER DOCUMENTATION COMPARISON
# ============================================================

st.subheader("🏦 Payer Documentation Failures")

payer_rows = []

for payer, count in payer_doc_failures.items():
    payer_rows.append({
        "Payer": payer,
        "Documentation Failures": count
    })

st.dataframe(payer_rows)

st.markdown("---")

# ============================================================
# DOCUMENTATION GAP ANALYSIS
# ============================================================

st.subheader("🕳️ Documentation Gaps")

gaps = []

# Clinics with missing documentation
for clinic_id, fail_count in clinic_doc_failures.items():
    if fail_count > 10:
        gaps.append(f"{clinic_id} has high documentation failure volume.")

# Payers with missing documentation
for payer, fail_count in payer_doc_failures.items():
    if fail_count > 10:
        gaps.append(f"{payer} has high documentation gaps across clinics.")

# Missing attachments
for clinic_id in clinic_ids:
    claims = load_clinic_claims(clinic_id)
    for claim_id in claims.keys():
        attachments = list_attachments(clinic_id, claim_id)
        if len(attachments) == 0:
            gaps.append(f"{clinic_id} / {claim_id} has no attachments uploaded.")

if not gaps:
    st.success("No major documentation gaps detected.")
else:
    for gap in gaps:
        st.write(f"- {gap}")

st.markdown("---")

# ============================================================
# DOCUMENTATION OPPORTUNITIES
# ============================================================

st.subheader("🚀 Documentation Improvement Opportunities")

opportunities = []

if compliance_score < 80:
    opportunities.append("Improve documentation workflows to raise compliance score.")

if total_doc_failures > 25:
    opportunities.append("High documentation failure volume — consider automation for documentation checks.")

if payer_doc_failures:
    opportunities.append("Payer-specific documentation automation recommended.")

if not opportunities:
    st.info("No major documentation opportunities detected.")
else:
    for opp in opportunities:
        st.write(f"- {opp}")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
