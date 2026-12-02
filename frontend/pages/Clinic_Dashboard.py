import streamlit as st
import requests
from pages.SessionGuard import require_login, require_roles

BASE_URL = "http://localhost:8000"

def run():
    token, role = require_login()
    require_roles(["biller", "clinic_admin", "doctor", "dso_owner"])

    st.title("🏥 Clinic Dashboard")

    resp_me = requests.get(f"{BASE_URL}/auth/me", params={"token": token})
    me = resp_me.json()
    clinic_id = me.get("clinic_id")

    if not clinic_id:
        st.error("You are not assigned to a clinic.")
        st.stop()

    st.success(f"Clinic ID: {clinic_id}")
    st.markdown("---")

    st.subheader("📷 Insurance Card OCR")

    uploaded_card = st.file_uploader("Upload Insurance Card Image", type=["png", "jpg", "jpeg"])

    if uploaded_card:
        if st.button("Extract Insurance Info"):
            files = {"file": uploaded_card}
            resp = requests.post(
                f"{BASE_URL}/insurance-ocr/extract",
                params={"token": token},
                files=files
            )

            if resp.status_code == 200:
                st.success("Insurance info extracted.")
                st.json(resp.json())
            else:
                st.error(resp.json().get("detail", "Failed to extract insurance info"))

    st.markdown("---")

    st.subheader("🧩 Set Coverage Rules (CDT Auto‑Category)")

    insurance_name = st.text_input("Insurance Name")
    plan_name = st.text_input("Plan Name")
    cdt_code = st.text_input("CDT Code (e.g. D1110)")

    category_display = "Unknown"

    if cdt_code:
        resp_cdt = requests.get(f"{BASE_URL}/cdt/category/{cdt_code}")
        if resp_cdt.status_code == 200:
            category_display = resp_cdt.json()["category"]
        else:
            category_display = "Not mapped"

    st.write(f"Detected Category: **{category_display}**")

    coverage_percent = st.slider("Coverage %", min_value=0, max_value=100, value=80)

    if st.button("Save Coverage Rule"):
        payload = {
            "insurance_name": insurance_name,
            "plan_name": plan_name,
            "cdt_code": cdt_code,
            "coverage_percent": coverage_percent / 100.0,
        }

        resp = requests.post(
            f"{BASE_URL}/coverage/set",
            json=payload,
            params={"token": token}
        )

        if resp.status_code == 200:
            st.success("Coverage rule saved.")
            st.json(resp.json())
        else:
            st.error(resp.json().get("detail", "Failed to save coverage rule"))

    st.markdown("---")

    st.subheader("🚨 Coverage-Based Underpayment Alerts")

    resp_claims = requests.get(f"{BASE_URL}/claims/list", params={"token": token})
    if resp_claims.status_code != 200:
        st.error(resp_claims.json().get("detail", "Unable to load claims"))
        st.stop()

    claims = resp_claims.json()
    alerts = []

    for c in claims:
        resp_est = requests.get(
            f"{BASE_URL}/coverage/estimate/{c['id']}",
            params={"token": token}
        )
        if resp_est.status_code == 200:
            est = resp_est.json()
            if est["is_underpaid"]:
                alerts.append(est)

    if alerts:
        for a in alerts:
            st.error(
                f"Claim #{a['claim_id']} underpaid vs coverage by ${a['underpayment']:.2f} "
                f"(CDT {a['cdt_code']} {a['coverage_percent']*100:.0f}% coverage)"
            )
    else:
        st.success("No coverage-based underpayment alerts.")
