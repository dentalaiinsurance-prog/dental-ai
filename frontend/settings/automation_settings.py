import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_automation_settings(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/settings/automation/get", headers=headers)
    return r.json() if r.status_code == 200 else None


def update_automation_settings(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/settings/automation/update", headers=headers, json=payload)
    return r.status_code == 200


def automation_settings_page(token):
    st.title("🤖 Automation Settings")

    settings = get_automation_settings(token)
    if settings is None:
        st.error("Unable to load automation settings.")
        return

    st.subheader("OCR Automation")
    ocr_enabled = st.checkbox("Enable OCR Automation", value=settings["ocr_enabled"])
    ocr_confidence = st.slider(
        "Minimum OCR Confidence Required",
        min_value=0,
        max_value=100,
        value=settings.get("ocr_confidence", 80)
    )

    st.write("---")

    st.subheader("EOB Extraction Automation")
    eob_enabled = st.checkbox("Enable EOB Extraction", value=settings["eob_enabled"])
    eob_retry = st.number_input(
        "EOB Extraction Retry Attempts",
        min_value=0,
        max_value=10,
        value=settings.get("eob_retry", 3)
    )

    st.write("---")

    st.subheader("ERA Parsing Automation")
    era_enabled = st.checkbox("Enable ERA Parsing", value=settings["era_enabled"])
    era_auto_post = st.checkbox(
        "Auto‑Post Payments from ERA",
        value=settings.get("era_auto_post", False)
    )

    st.write("---")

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

    st.subheader("Auto‑Follow‑Up Rules")
    auto_followup = st.checkbox(
        "Enable Auto‑Follow‑Up",
        value=settings["auto_followup_enabled"]
    )
    followup_days = st.number_input(
        "Days After Claim Submission to Trigger Follow‑Up",
        min_value=1,
        max_value=60,
        value=settings.get("followup_days", 14)
    )

    st.write("---")

    st.subheader("Auto‑Appeal Rules")
    auto_appeal = st.checkbox(
        "Enable Auto‑Appeal",
        value=settings["auto_appeal_enabled"]
    )
    appeal_trigger_codes = st.text_area(
        "Denial Codes That Trigger Auto‑Appeal",
        value=", ".join(settings.get("appeal_trigger_codes", []))
    )

    st.write("---")

    st.subheader("Auto‑Rebill Rules")
    auto_rebill = st.checkbox(
        "Enable Auto‑Rebill",
        value=settings["auto_rebill_enabled"]
    )
    rebill_trigger_codes = st.text_area(
        "Denial Codes That Trigger Auto‑Rebill",
        value=", ".join(settings.get("rebill_trigger_codes", []))
    )

    st.write("---")

    st.subheader("Automation Failure Handling")
    retry_attempts = st.number_input(
        "Automation Retry Attempts",
        min_value=0,
        max_value=10,
        value=settings.get("retry_attempts", 3)
    )
    escalate_after = st.number_input(
        "Escalate to Staff After X Failures",
        min_value=1,
        max_value=10,
        value=settings.get("escalate_after", 3)
    )

    st.write("---")

    st.subheader("Logging & Debugging")
    log_level = st.selectbox(
        "Automation Log Verbosity",
        ["error", "warning", "info", "debug"],
        index=["error", "warning", "info", "debug"].index(settings.get("log_level", "info"))
    )

    if st.button("Save Automation Settings"):
        payload = {
            "ocr_enabled": ocr_enabled,
            "ocr_confidence": ocr_confidence,
            "eob_enabled": eob_enabled,
            "eob_retry": eob_retry,
            "era_enabled": era_enabled,
            "era_auto_post": era_auto_post,
            "underpayment_enabled": underpay_enabled,
            "underpayment_threshold": underpay_threshold,
            "auto_followup_enabled": auto_followup,
            "followup_days": followup_days,
            "auto_appeal_enabled": auto_appeal,
            "appeal_trigger_codes": [c.strip() for c in appeal_trigger_codes.split(",") if c.strip()],
            "auto_rebill_enabled": auto_rebill,
            "rebill_trigger_codes": [c.strip() for c in rebill_trigger_codes.split(",") if c.strip()],
            "retry_attempts": retry_attempts,
            "escalate_after": escalate_after,
            "log_level": log_level
        }

        if update_automation_settings(payload, token):
            st.success("Automation settings updated.")
        else:
            st.error("Failed to update automation settings.")
