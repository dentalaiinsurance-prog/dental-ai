import streamlit as st
import requests

ANALYTICS_API = "http://localhost:8000/analytics"
EVENT_API = "http://localhost:8000/events"


# ============================================================
# LOAD ANALYTICS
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
# LOAD CLINIC EVENTS
# ============================================================

def load_clinic_events(clinic_id: str):
    try:
        response = requests.get(f"{EVENT_API}/{clinic_id}")
        return response.json().get("events", [])
    except Exception:
        return []


# ============================================================
# PAGE UI
# ============================================================

st.title("🏦 Payer Performance Dashboard (DSO-Level)")
st.caption("Cross-clinic payer intelligence: denials, underpayments, documentation failures, automation gaps, and revenue leakage.")

clinic_list_text = st.text_area(
    "Enter clinic IDs (one per line)",
    "clinic_001\nclinic_002\nclinic_003"
)

clinic_ids = [c.strip() for c in clinic_list_text.split("\n") if c.strip()]

st.markdown("---")

# ============================================================
# LOAD GLOBAL ANALYTICS
# ============================================================

denials = load_denials()
underpayments = load_underpayments()

# ============================================================
# BUILD PAYER LIST
# ============================================================

payers = sorted(set(list(denials.keys()) + list(underpayments.keys())))

if not payers:
    st.info("No payer analytics available.")
    st.stop()

# ============================================================
# SUMMARY METRICS
# ============================================================

st.subheader("📊 DSO-Level Payer KPIs")

total_denials = sum(sum(reasons.values()) for reasons in denials.values())
total_underpay_count = sum(data["count"] for data in underpayments.values())
total_underpaid_amount = sum(data["total_underpaid"] for data in underpayments.values())

col1, col2, col3 = st.columns(3)

col1.metric("Total Denials", total_denials)
col2.metric("Underpayments", total_underpay_count)
col3.metric("Underpaid ($)", total_underpaid_amount)

st.markdown("---")

# ============================================================
# PAYER SCORECARDS
# ============================================================

st.subheader("🏦 Payer Scorecards")

for payer in payers:
    st.markdown(f"### 🔹 {payer.upper()}")

    payer_denials = sum(denials.get(payer, {}).values())
    payer_underpay_count = underpayments.get(payer, {}).get("count", 0)
    payer_underpay_total = underpayments.get(payer, {}).get("total_underpaid", 0)

    # Documentation failures across clinics
    doc_failures = 0
    for clinic_id in clinic_ids:
        events = load_clinic_events(clinic_id)
        for event in events:
            if event["step"].split("_")[0].upper() == payer.upper():
                if (
                    "documentation" in event["step"].lower()
                    or "missing" in event["step"].lower()
                    or "required" in event["step"].lower()
                ):
                    doc_failures += 1

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Denials", payer_denials)
    col2.metric("Underpayments", payer_underpay_count)
    col3.metric("Underpaid ($)", payer_underpay_total)
    col4.metric("Doc Failures", doc_failures)

    # Insights
    insights = []
    if payer_denials > 0:
        insights.append("High denial activity — review documentation and coding alignment.")
    if payer_underpay_count > 0:
        insights.append("Underpayment behavior detected — consider automated appeal triggers.")
    if payer_underpay_total > 0:
        insights.append(f"Revenue leakage: ${payer_underpay_total} underpaid.")
    if doc_failures > 0:
        insights.append("Documentation failures detected — review payer-specific requirements.")

    if insights:
        st.write("**Insights:**")
        for insight in insights:
            st.write(f"- {insight}")
    else:
        st.info("No significant payer issues detected.")

    st.markdown("---")

# ============================================================
# CROSS-CLINIC PAYER COMPARISON
# ============================================================

st.subheader("📈 Cross-Clinic Payer Comparison")

comparison_rows = []

for payer in payers:
    comparison_rows.append({
        "Payer": payer,
        "Denials": sum(denials.get(payer, {}).values()),
        "Underpayments": underpayments.get(payer, {}).get("count", 0),
        "Underpaid ($)": underpayments.get(payer, {}).get("total_underpaid", 0)
    })

st.dataframe(comparison_rows)

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
