import streamlit as st
import requests

ANALYTICS_API = "http://localhost:8000/analytics"
METADATA_API = "http://localhost:8000/claim-metadata"
EVENT_API = "http://localhost:8000/events"


# ============================================================
# LOAD ANALYTICS
# ============================================================

def load_underpayments():
    try:
        response = requests.get(f"{ANALYTICS_API}/underpayments")
        return response.json().get("summary", {})
    except Exception:
        return {}

def load_denials():
    try:
        response = requests.get(f"{ANALYTICS_API}/denials")
        return response.json().get("summary", {})
    except Exception:
        return {}


# ============================================================
# LOAD CLINIC CLAIM METADATA
# ============================================================

def load_clinic_claims(clinic_id: str):
    try:
        response = requests.get(f"{METADATA_API}/{clinic_id}")
        return response.json().get("metadata", {})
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

st.title("💵 DSO Financial Dashboard")
st.caption("Cross-clinic financial intelligence: billed, allowed, paid, underpaid, recoverable revenue, and payer financial behavior.")

clinic_list_text = st.text_area(
    "Enter clinic IDs (one per line)",
    "clinic_001\nclinic_002\nclinic_003"
)

clinic_ids = [c.strip() for c in clinic_list_text.split("\n") if c.strip()]

st.markdown("---")

# ============================================================
# LOAD GLOBAL ANALYTICS
# ============================================================

underpayments = load_underpayments()
denials = load_denials()

# ============================================================
# DSO FINANCIAL AGGREGATION
# ============================================================

total_billed = 0
total_allowed = 0
total_paid = 0
total_underpaid = 0

for clinic_id in clinic_ids:
    claims = load_clinic_claims(clinic_id)

    for claim_id, meta in claims.items():
        total_billed += meta.get("billed_amount", 0)
        total_allowed += meta.get("allowed_amount", 0)
        total_paid += meta.get("paid_amount", 0)

total_underpaid = total_allowed - total_paid
recoverable_revenue = sum(data["total_underpaid"] for data in underpayments.values())

# ============================================================
# DSO SUMMARY PANEL
# ============================================================

st.subheader("📊 DSO-Level Financial KPIs")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Billed ($)", total_billed)
col2.metric("Total Allowed ($)", total_allowed)
col3.metric("Total Paid ($)", total_paid)
col4.metric("Underpaid ($)", total_underpaid)

st.markdown("---")

# ============================================================
# RECOVERABLE REVENUE
# ============================================================

st.subheader("💰 Recoverable Revenue")

st.metric("Recoverable Revenue ($)", recoverable_revenue)

if recoverable_revenue > 0:
    st.success("Revenue leakage detected — underpayment recovery recommended.")
else:
    st.info("No recoverable revenue detected.")

st.markdown("---")

# ============================================================
# CLINIC FINANCIAL COMPARISON
# ============================================================

st.subheader("🏥 Clinic Financial Comparison")

clinic_rows = []

for clinic_id in clinic_ids:
    claims = load_clinic_claims(clinic_id)

    billed = sum(meta.get("billed_amount", 0) for meta in claims.values())
    allowed = sum(meta.get("allowed_amount", 0) for meta in claims.values())
    paid = sum(meta.get("paid_amount", 0) for meta in claims.values())
    underpaid = allowed - paid

    clinic_rows.append({
        "Clinic": clinic_id,
        "Billed ($)": billed,
        "Allowed ($)": allowed,
        "Paid ($)": paid,
        "Underpaid ($)": underpaid
    })

st.dataframe(clinic_rows)

st.markdown("---")

# ============================================================
# PAYER FINANCIAL COMPARISON
# ============================================================

st.subheader("🏦 Payer Financial Comparison")

payer_rows = []

for payer, data in underpayments.items():
    payer_rows.append({
        "Payer": payer,
        "Underpayments": data["count"],
        "Underpaid ($)": data["total_underpaid"]
    })

st.dataframe(payer_rows)

st.markdown("---")

# ============================================================
# REVENUE LEAKAGE HEATMAP (TEXT-BASED)
# ============================================================

st.subheader("🔥 Revenue Leakage Heatmap (Text-Based)")

for payer, data in underpayments.items():
    leakage = data["total_underpaid"]
    if leakage > 0:
        st.write(f"**{payer.upper()}** — 🔥 Leakage: ${leakage}")
    else:
        st.write(f"**{payer.upper()}** — No leakage")

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
