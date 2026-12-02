import streamlit as st
import requests

EVENT_API = "http://localhost:8000/events"
ANALYTICS_API = "http://localhost:8000/analytics"


# ============================================================
# LOAD EVENTS FOR CLINIC
# ============================================================

def load_events(clinic_id: str):
    try:
        response = requests.get(f"{EVENT_API}/{clinic_id}")
        return response.json().get("events", [])
    except Exception:
        return []


# ============================================================
# LOAD ANALYTICS (GLOBAL)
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

st.title("🏢 DSO Multi‑Clinic Dashboard")
st.caption("High-level intelligence across all clinics in your organization.")

st.markdown("---")

# ============================================================
# INPUT: LIST OF CLINICS
# ============================================================

st.subheader("📋 Clinics Under Management")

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
# SUMMARY TABLE
# ============================================================

st.subheader("📊 Multi‑Clinic Summary")

summary_rows = []

for clinic_id in clinic_ids:
    events = load_events(clinic_id)

    total_events = len(events)

    # Denials for this clinic
    clinic_denials = 0
    for payer, reasons in denials.items():
        clinic_denials += sum(reasons.values())

    # Underpayments for this clinic
    clinic_underpay_count = 0
    clinic_underpay_total = 0
    for payer, data in underpayments.items():
        clinic_underpay_count += data["count"]
        clinic_underpay_total += data["total_underpaid"]

    summary_rows.append({
        "Clinic": clinic_id,
        "Automation Events": total_events,
        "Denials": clinic_denials,
        "Underpayments": clinic_underpay_count,
        "Underpaid ($)": clinic_underpay_total
    })

st.dataframe(summary_rows)

st.markdown("---")

# ============================================================
# CLINIC‑BY‑CLINIC DETAIL
# ============================================================

st.subheader("🏥 Clinic Intelligence Breakdown")

for clinic_id in clinic_ids:
    st.markdown(f"## 🔹 {clinic_id}")

    events = load_events(clinic_id)

    # Metrics
    total_events = len(events)

    clinic_denials = sum(
        sum(reasons.values()) for reasons in denials.values()
    )

    clinic_underpay_count = sum(
        data["count"] for data in underpayments.values()
    )

    clinic_underpay_total = sum(
        data["total_underpaid"] for data in underpayments.values()
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Automation Events", total_events)
    col2.metric("Denials", clinic_denials)
    col3.metric("Underpayments", clinic_underpay_count)
    col4.metric("Underpaid ($)", clinic_underpay_total)

    st.markdown("### 🕒 Recent Automation Events")

    if not events:
        st.info("No events for this clinic.")
    else:
        events = list(reversed(events))  # newest first
        for event in events[:10]:  # show last 10
            with st.expander(f"{event['step']} — Claim {event['claim_id']}"):
                st.json(event["result"])

    st.markdown("---")
