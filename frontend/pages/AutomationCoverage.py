import streamlit as st
import requests

EVENT_API = "http://localhost:8000/events"
ANALYTICS_API = "http://localhost:8000/analytics"


# ============================================================
# LOAD EVENTS (automation steps)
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

st.title("🤖 Automation Coverage Dashboard")
st.caption("Measure automation coverage, identify gaps, and highlight automation opportunities.")

clinic_id = st.text_input("Clinic ID", "clinic_001")

st.markdown("---")

# ============================================================
# LOAD DATA
# ============================================================

events = load_events(clinic_id)
denials = load_denials()
underpayments = load_underpayments()

# ============================================================
# AUTOMATION COVERAGE CALCULATION
# ============================================================

# Count automation steps
automation_steps = len(events)

# Estimate coverage score (simple heuristic)
if automation_steps == 0:
    coverage_score = 10
elif automation_steps < 10:
    coverage_score = 40
elif automation_steps < 25:
    coverage_score = 70
else:
    coverage_score = 90

# Identify automated payers
automated_payers = set()
for event in events:
    payer = event["step"].split("_")[0].upper()
    automated_payers.add(payer)

# Identify payers with no automation
all_payers = set(list(denials.keys()) + list(underpayments.keys()))
non_automated_payers = all_payers - automated_payers

# ============================================================
# SUMMARY METRICS
# ============================================================

st.subheader("📊 Automation Coverage Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Automation Steps", automation_steps)
col2.metric("Automated Payers", len(automated_payers))
col3.metric("Coverage Score", f"{coverage_score}/100")

st.markdown("---")

# ============================================================
# AUTOMATED PAYERS
# ============================================================

st.subheader("🏦 Automated Payers")

if not automated_payers:
    st.info("No payers have automation coverage yet.")
else:
    for payer in sorted(automated_payers):
        st.write(f"- **{payer}** is automated")

st.markdown("---")

# ============================================================
# NON-AUTOMATED PAYERS
# ============================================================

st.subheader("⚠️ Payers Without Automation")

if not non_automated_payers:
    st.success("All payers have automation coverage.")
else:
    for payer in sorted(non_automated_payers):
        st.write(f"- **{payer}** has no automation coverage")

st.markdown("---")

# ============================================================
# AUTOMATION GAP ANALYSIS
# ============================================================

st.subheader("🕳️ Automation Gaps")

gaps = []

if automation_steps < 10:
    gaps.append("Low automation activity — consider enabling more automation packs.")

if len(non_automated_payers) > 0:
    gaps.append("Some payers lack automation — add payer-specific automation plugins.")

if len(events) > 0 and "documentation" not in " ".join([e["step"].lower() for e in events]):
    gaps.append("Documentation automation missing — consider adding documentation plugins.")

if not gaps:
    st.success("No major automation gaps detected.")
else:
    for gap in gaps:
        st.write(f"- {gap}")

st.markdown("---")

# ============================================================
# AUTOMATION OPPORTUNITY INSIGHTS
# ============================================================

st.subheader("🚀 Automation Opportunities")

opportunities = []

if len(non_automated_payers) > 0:
    opportunities.append("High-value opportunity: automate non-covered payers.")

if len(events) > 20:
    opportunities.append("Automation maturity increasing — consider advanced automation packs.")

if len(denials) > 0:
    opportunities.append("Denial automation opportunity: add denial prediction and appeal automation.")

if len(underpayments) > 0:
    opportunities.append("Underpayment automation opportunity: add automated underpayment detection.")

if not opportunities:
    st.info("No automation opportunities detected.")
else:
    for opp in opportunities:
        st.write(f"- {opp}")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
