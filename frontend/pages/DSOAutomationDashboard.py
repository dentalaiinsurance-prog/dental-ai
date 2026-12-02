import streamlit as st
import requests

EVENT_API = "http://localhost:8000/events"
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
# LOAD GLOBAL ANALYTICS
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

st.title("🤖 DSO Automation Dashboard")
st.caption("Automation coverage, gaps, maturity, and opportunities across all clinics.")

clinic_list_text = st.text_area(
    "Enter clinic IDs (one per line)",
    "clinic_001\nclinic_002\nclinic_003"
)

clinic_ids = [c.strip() for c in clinic_list_text.split("\n") if c.strip()]

st.markdown("---")

# ============================================================
# LOAD DATA
# ============================================================

denials = load_denials()
underpayments = load_underpayments()

# ============================================================
# AUTOMATION AGGREGATION
# ============================================================

total_automation_events = 0
payer_automation = {}
clinic_automation = {}

for clinic_id in clinic_ids:
    events = load_clinic_events(clinic_id)
    clinic_automation[clinic_id] = len(events)
    total_automation_events += len(events)

    for event in events:
        payer = event["step"].split("_")[0].upper()
        payer_automation[payer] = payer_automation.get(payer, 0) + 1

# Automation maturity score (simple heuristic)
if total_automation_events == 0:
    maturity_score = 10
elif total_automation_events < 50:
    maturity_score = 40
elif total_automation_events < 150:
    maturity_score = 70
else:
    maturity_score = 90

# ============================================================
# SUMMARY PANEL
# ============================================================

st.subheader("📊 DSO Automation KPIs")

col1, col2, col3 = st.columns(3)

col1.metric("Automation Events", total_automation_events)
col2.metric("Automated Payers", len(payer_automation))
col3.metric("Maturity Score", f"{maturity_score}/100")

st.markdown("---")

# ============================================================
# CLINIC AUTOMATION COMPARISON
# ============================================================

st.subheader("🏥 Clinic Automation Comparison")

clinic_rows = []

for clinic_id in clinic_ids:
    clinic_rows.append({
        "Clinic": clinic_id,
        "Automation Events": clinic_automation.get(clinic_id, 0)
    })

st.dataframe(clinic_rows)

st.markdown("---")

# ============================================================
# PAYER AUTOMATION COVERAGE
# ============================================================

st.subheader("🏦 Payer Automation Coverage")

payer_rows = []

for payer, count in payer_automation.items():
    payer_rows.append({
        "Payer": payer,
        "Automation Events": count
    })

st.dataframe(payer_rows)

st.markdown("---")

# ============================================================
# AUTOMATION GAPS
# ============================================================

st.subheader("🕳️ Automation Gaps")

gaps = []

# Payers with no automation
all_payers = set(list(denials.keys()) + list(underpayments.keys()))
non_automated_payers = all_payers - set(payer_automation.keys())

if non_automated_payers:
    gaps.append(f"Payers with no automation: {', '.join(non_automated_payers)}")

# Clinics with low automation
for clinic_id, count in clinic_automation.items():
    if count < 10:
        gaps.append(f"{clinic_id} has low automation coverage.")

# Documentation automation gap
doc_gap_detected = False
for clinic_id in clinic_ids:
    events = load_clinic_events(clinic_id)
    if not any("documentation" in e["step"].lower() for e in events):
        doc_gap_detected = True

if doc_gap_detected:
    gaps.append("Documentation automation missing in one or more clinics.")

if not gaps:
    st.success("No major automation gaps detected.")
else:
    for gap in gaps:
        st.write(f"- {gap}")

st.markdown("---")

# ============================================================
# AUTOMATION OPPORTUNITIES
# ============================================================

st.subheader("🚀 Automation Opportunities")

opportunities = []

if non_automated_payers:
    opportunities.append("High-value opportunity: automate non-covered payers.")

if maturity_score < 70:
    opportunities.append("Automation maturity is moderate — consider expanding automation packs.")

if len(underpayments) > 0:
    opportunities.append("Underpayment automation opportunity: add automated underpayment detection.")

if len(denials) > 0:
    opportunities.append("Denial automation opportunity: add denial prediction and appeal automation.")

if not opportunities:
    st.info("No automation opportunities detected.")
else:
    for opp in opportunities:
        st.write(f"- {opp}")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
