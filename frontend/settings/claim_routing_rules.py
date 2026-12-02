import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_routing_settings(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/settings/routing/get", headers=headers)
    return r.json() if r.status_code == 200 else None


def update_routing_settings(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/settings/routing/update", headers=headers, json=payload)
    return r.status_code == 200


def claim_routing_rules_page(token):
    st.title("🛣️ Claim Routing Rules")

    settings = get_routing_settings(token)
    if settings is None:
        st.error("Unable to load routing settings.")
        return

    st.subheader("Routing by Payer")
    payer_rules = st.text_area(
        "Payer Routing Rules",
        value=settings.get("payer_rules", "")
    )

    st.write("---")

    st.subheader("Routing by CDT Code")
    cdt_rules = st.text_area(
        "CDT Routing Rules",
        value=settings.get("cdt_rules", "")
    )

    st.write("---")

    st.subheader("Routing by Denial Reason")
    denial_rules = st.text_area(
        "Denial Routing Rules",
        value=settings.get("denial_rules", "")
    )

    st.write("---")

    st.subheader("Routing by Claim Status")
    status_rules = st.text_area(
        "Status Routing Rules",
        value=settings.get("status_rules", "")
    )

    st.write("---")

    st.subheader("Routing by Provider")
    provider_rules = st.text_area(
        "Provider Routing Rules",
        value=settings.get("provider_rules", "")
    )

    st.write("---")

    st.subheader("Routing by Automation Outcome")
    automation_rules = st.text_area(
        "Automation Routing Rules",
        value=settings.get("automation_rules", "")
    )

    st.write("---")

    st.subheader("Routing by Financial Thresholds")
    financial_rules = st.text_area(
        "Financial Routing Rules",
        value=settings.get("financial_rules", "")
    )

    st.write("---")

    st.subheader("Routing by Document Type")
    document_rules = st.text_area(
        "Document Routing Rules",
        value=settings.get("document_rules", "")
    )

    st.write("---")

    st.subheader("Custom Routing Conditions")
    custom_rules = st.text_area(
        "Custom Routing Rules",
        value=settings.get("custom_rules", "")
    )

    if st.button("Save Routing Rules"):
        payload = {
            "payer_rules": payer_rules,
            "cdt_rules": cdt_rules,
            "denial_rules": denial_rules,
            "status_rules": status_rules,
            "provider_rules": provider_rules,
            "automation_rules": automation_rules,
            "financial_rules": financial_rules,
            "document_rules": document_rules,
            "custom_rules": custom_rules
        }

        if update_routing_settings(payload, token):
            st.success("Routing rules updated.")
        else:
            st.error("Failed to update routing rules.")
