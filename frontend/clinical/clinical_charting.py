import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_chart(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/clinical/{patient_id}/chart", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def save_tooth(patient_id, tooth_number, data, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"tooth_number": tooth_number, "data": data}
    r = requests.post(f"{API_BASE}/clinical/{patient_id}/tooth", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def save_perio(patient_id, perio_data, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"perio": perio_data}
    r = requests.post(f"{API_BASE}/clinical/{patient_id}/perio", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# TOOTH EDITOR
# -------------------------
def tooth_editor(tooth_number, existing):
    st.subheader(f"Tooth {tooth_number}")

    data = {}

    data["status"] = st.selectbox(
        "Status",
        ["Healthy", "Missing", "Implant", "Crown", "Filling", "Bridge", "Root Canal"],
        index=["Healthy", "Missing", "Implant", "Crown", "Filling", "Bridge", "Root Canal"].index(
            existing.get("status", "Healthy")
        )
    )

    data["notes"] = st.text_area(
        "Clinical Notes",
        value=existing.get("notes", "")
    )

    data["history"] = st.text_area(
        "Procedure History",
        value=existing.get("history", "")
    )

    if st.button(f"Save Tooth {tooth_number}"):
        return data

    return None

# -------------------------
# PERIODONTAL CHARTING
# -------------------------
def perio_editor(existing):
    st.subheader("Periodontal Charting")

    df = pd.DataFrame(existing, columns=["tooth", "depth", "bleeding", "mobility"])

    edited_df = st.data_editor(
        df,
        num_rows="dynamic",
        key="perio_editor"
    )

    if st.button("Save Perio Chart"):
        return edited_df.to_dict(orient="records")

    return None

# -------------------------
# MAIN PAGE
# -------------------------
def clinical_charting_page(token):
    st.title("🦷 Clinical Charting")

    patient_id = st.text_input("Enter Patient ID")

    if not patient_id:
        return

    if st.button("Load Chart"):
        with st.spinner("Loading clinical chart..."):
            chart = get_chart(patient_id, token)

        if chart is None:
            st.error("Failed to load chart.")
            return

        # -------------------------
        # Patient Info
        # -------------------------
        st.subheader("Patient Information")
        st.write(f"**Name:** {chart.get('name', '')}")
        st.write(f"**DOB:** {chart.get('dob', '')}")
        st.write(f"**Payer:** {chart.get('payer_name', '')}")

        st.write("---")

        # -------------------------
        # Odontogram (Tooth Chart)
        # -------------------------
        st.subheader("Odontogram")

        teeth = chart.get("teeth", {})

        selected_tooth = st.selectbox(
            "Select Tooth",
            list(teeth.keys())
        )

        existing = teeth.get(selected_tooth, {})
        updated = tooth_editor(selected_tooth, existing)

        if updated:
            result = save_tooth(patient_id, selected_tooth, updated, token)
            if result is None:
                st.error("Failed to save tooth.")
            else:
                st.success("Tooth updated successfully!")
                st.rerun()

        st.write("---")

        # -------------------------
        # Periodontal Charting
        # -------------------------
        perio_data = chart.get("perio", [])
        updated_perio = perio_editor(perio_data)

        if updated_perio:
            result = save_perio(patient_id, updated_perio, token)
            if result is None:
                st.error("Failed to save perio chart.")
            else:
                st.success("Periodontal chart updated!")
                st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
