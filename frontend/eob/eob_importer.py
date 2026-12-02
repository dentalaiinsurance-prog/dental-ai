import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"


def upload_era(file_bytes, filename, token):
    headers = {"Authorization": f"Bearer {token}"}
    files = {
        "file": (filename, file_bytes, "application/text")
    }
    r = requests.post(f"{API_BASE}/era/upload", headers=headers, files=files)
    return r.status_code == 200, r.json() if r.status_code == 200 else None


def parse_era(era_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/era/parse/{era_id}", headers=headers)
    return r.status_code == 200, r.json() if r.status_code == 200 else None


def get_era_details(era_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/era/details/{era_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def get_era_claims(era_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/era/claims/{era_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def era_importer_page(token):
    st.title("📥 ERA Importer (835 Files)")

    # -------------------------
    # Upload ERA File
    # -------------------------
    st.subheader("Upload ERA (835) File")

    file = st.file_uploader("Upload ERA File", type=["txt", "835", "era"])

    if st.button("Upload ERA"):
        if file is None:
            st.error("Please upload an ERA file.")
        else:
            ok, result = upload_era(file.read(), file.name, token)
            if ok:
                st.success("ERA uploaded successfully.")
                st.write(f"**ERA ID:** {result['era_id']}")
                st.session_state["era_id"] = result["era_id"]
            else:
                st.error("Failed to upload ERA.")

    st.write("---")

    # -------------------------
    # Parse ERA
    # -------------------------
    st.subheader("Parse ERA")

    era_id = st.text_input(
        "ERA ID (auto-filled if upload succeeded)",
        value=st.session_state.get("era_id", "")
    )

    if st.button("Parse ERA File"):
        if not era_id:
            st.error("ERA ID is required.")
        else:
            ok, result = parse_era(era_id, token)
            if ok:
                st.success("ERA parsed successfully.")
                st.json(result)
            else:
                st.error("Failed to parse ERA.")

    st.write("---")

    # -------------------------
    # ERA Summary
    # -------------------------
    st.subheader("📄 ERA Summary")

    if st.button("Load ERA Summary"):
        if not era_id:
            st.error("ERA ID required.")
        else:
            details = get_era_details(era_id, token)
            if details is None:
                st.error("ERA details not found.")
            else:
                st.success("ERA Summary Loaded")

                st.write(f"**ERA ID:** {details['era_id']}")
                st.write(f"**Payer:** {details['payer_name']}")
                st.write(f"**Payment Date:** {details['payment_date']}")
                st.write(f"**Total Paid:** ${details['total_paid']}")

                st.write("---")
                st.subheader("Adjustments Summary")
                for adj in details["adjustments"]:
                    st.write(f"- {adj['reason']} — ${adj['amount']}")

    st.write("---")

    # -------------------------
    # Claim-Level Payments
    # -------------------------
    st.subheader("💰 Claim-Level Payments")

    if st.button("Load Claim Payments"):
        if not era_id:
            st.error("ERA ID required.")
        else:
            claims = get_era_claims(era_id, token)
            if claims is None:
                st.error("No claim payments found.")
            else:
                st.success("Claim Payments Loaded")

                for c in claims:
                    with st.expander(
                        f"Claim {c['claim_id']} — Paid ${c['paid_amount']} — Patient Resp ${c['patient_responsibility']}"
                    ):
                        st.write(f"**Claim ID:** {c['claim_id']}")
                        st.write(f"**Paid Amount:** ${c['paid_amount']}")
                        st.write(f"**Patient Responsibility:** ${c['patient_responsibility']}")

                        st.write("### Line Items")
                        for line in c["lines"]:
                            st.write(
                                f"- {line['code']} — Allowed ${line['allowed_amount']} — Paid ${line['paid_amount']}"
                            )

                        if "adjustments" in c:
                            st.write("### Adjustments")
                            for adj in c["adjustments"]:
                                st.write(f"- {adj['reason']} — ${adj['amount']}")
