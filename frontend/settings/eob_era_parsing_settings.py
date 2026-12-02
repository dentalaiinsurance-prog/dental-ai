import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_parsing_settings(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/settings/parsing/get", headers=headers)
    return r.json() if r.status_code == 200 else None


def update_parsing_settings(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/settings/parsing/update", headers=headers, json=payload)
    return r.status_code == 200


def eob_era_parsing_settings_page(token):
    st.title("📑 EOB/ERA Parsing Settings")

    settings = get_parsing_settings(token)
    if settings is None:
        st.error("Unable to load parsing settings.")
        return

    # -------------------------
    # EOB Parsing
    # -------------------------
    st.subheader("EOB Parsing Rules")

    eob_enabled = st.checkbox("Enable EOB Parsing", value=settings["eob_enabled"])
    eob_code_map = st.text_area(
        "CDT Code Mapping (EOB)",
        value=settings.get("eob_code_map", "")
    )
    eob_denial_map = st.text_area(
        "Denial Reason Mapping (EOB)",
        value=settings.get("eob_denial_map", "")
    )
    eob_adjustment_map = st.text_area(
        "Adjustment Code Mapping (EOB)",
        value=settings.get("eob_adjustment_map", "")
    )

    st.write("---")

    # -------------------------
    # ERA Parsing
    # -------------------------
    st.subheader("ERA Parsing Rules")

    era_enabled = st.checkbox("Enable ERA Parsing", value=settings["era_enabled"])
    era_auto_post = st.checkbox(
        "Auto‑Post Payments from ERA",
        value=settings.get("era_auto_post", False)
    )
    era_code_map = st.text_area(
        "CDT Code Mapping (ERA)",
        value=settings.get("era_code_map", "")
    )
    era_denial_map = st.text_area(
        "Denial Reason Mapping (ERA)",
        value=settings.get("era_denial_map", "")
    )
    era_adjustment_map = st.text_area(
        "Adjustment Code Mapping (ERA)",
        value=settings.get("era_adjustment_map", "")
    )

    st.write("---")

    # -------------------------
    # Underpayment Detection
    # -------------------------
    st.subheader("Underpayment Detection")

    underpay_enabled = st.checkbox(
        "Enable Underpayment Detection",
        value=settings["underpayment_enabled"]
    )
    underpay_threshold = st.number_input(
        "Underpayment Threshold ($)",
        min_value=0.0,
        value=float(settings.get("underpayment_threshold", 0.0))
    )

    st.write("---")

    # -------------------------
    # Auto‑Appeal & Auto‑Rebill
    # -------------------------
    st.subheader("Auto‑Appeal & Auto‑Rebill")

    auto_appeal = st.checkbox(
        "Enable Auto‑Appeal",
        value=settings["auto_appeal_enabled"]
    )
    appeal_trigger_codes = st.text_area(
        "Denial Codes That Trigger Auto‑Appeal",
        value=", ".join(settings.get("appeal_trigger_codes", []))
    )

    auto_rebill = st.checkbox(
        "Enable Auto‑Rebill",
        value=settings["auto_rebill_enabled"]
    )
    rebill_trigger_codes = st.text_area(
        "Denial Codes That Trigger Auto‑Rebill",
        value=", ".join(settings.get("rebill_trigger_codes", []))
    )

    st.write("---")

    # -------------------------
    # Error Handling & Logging
    # -------------------------
    st.subheader("Error Handling & Logging")

    retry_attempts = st.number_input(
        "Parsing Retry Attempts",
        min_value=0,
        max_value=10,
        value=settings.get("retry_attempts", 2)
    )
    escalate_after = st.number_input(
        "Escalate After X Failures",
        min_value=1,
        max_value=10,
        value=settings.get("escalate_after", 3)
    )

    log_level = st.selectbox(
        "Log Verbosity",
        ["error", "warning", "info", "debug"],
        index=["error", "warning", "info", "debug"].index(settings.get("log_level", "info"))
    )

    if st.button("Save Parsing Settings"):
        payload = {
            "eob_enabled": eob_enabled,
            "eob_code_map": eob_code_map,
            "eob_denial_map": eob_denial_map,
            "eob_adjustment_map": eob_adjustment_map,
            "era_enabled": era_enabled,
            "era_auto_post": era_auto_post,
            "era_code_map": era_code_map,
            "era_denial_map": era_denial_map,
            "era_adjustment_map": era_adjustment_map,
            "underpayment_enabled": underpay_enabled,
            "underpayment_threshold": underpay_threshold,
            "auto_appeal_enabled": auto_appeal,
            "appeal_trigger_codes": [c.strip() for c in appeal_trigger_codes.split(",") if c.strip()],
            "auto_rebill_enabled": auto_rebill,
            "rebill_trigger_codes": [c.strip() for c in rebill_trigger_codes.split(",") if c.strip()],
            "retry_attempts": retry_attempts,
            "escalate_after": escalate_after,
            "log_level": log_level
        }

        if update_parsing_settings(payload, token):
            st.success("Parsing settings updated.")
        else:
            st.error("Failed to update parsing settings.")
