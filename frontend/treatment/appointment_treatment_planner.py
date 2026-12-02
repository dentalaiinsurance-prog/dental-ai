import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_patient_schedule(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/treatment/{patient_id}/schedule", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def save_appointment(patient_id, appointment, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/treatment/{patient_id}/appointment", json=appointment, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def delete_appointment(patient_id, appt_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/treatment/{patient_id}/appointment/{appt_id}", headers=headers)
    return r.status_code == 200

# -------------------------
# APPOINTMENT FORM
# -------------------------
def appointment_form(existing=None):
    st.subheader("Appointment Editor")

    appt = {}

    appt["id"] = existing.get("id") if existing else None

    appt["date"] = st.date_input(
        "Appointment Date",
        value=pd.to_datetime(existing.get("date")).date()
        if existing and existing.get("date")
        else None
    )

    appt["time"] = st.text_input(
        "Time (e.g., 2:30 PM)",
        value=existing.get("time", "") if existing else ""
    )

    appt["provider"] = st.text_input(
        "Provider",
        value=existing.get("provider", "") if existing else ""
    )

    st.write("### Planned Treatments")

    treatment_data = existing.get("treatments", []) if existing else []

    df = pd.DataFrame(treatment_data, columns=["cdt_code", "description", "estimated_allowed", "estimated_patient_resp"])

    edited_df = st.data_editor(
        df,
        num_rows="dynamic",
        key="treatment_editor"
    )

    appt["treatments"] = edited_df.to_dict(orient="records")

    appt["notes"] = st.text_area(
        "Appointment Notes",
        value=existing.get("notes", "") if existing else ""
    )

    if st.button("Save Appointment"):
        return appt

    return None

# -------------------------
# MAIN PAGE
# -------------------------
def appointment_treatment_planner_page(token):
    st.title("📅 Appointment & Treatment Planner")

    patient_id = st.text_input("Enter Patient ID")

    if not patient_id:
        return

    if st.button("Load Schedule"):
        with st.spinner("Loading patient schedule..."):
            schedule = get_patient_schedule(patient_id, token)

        if schedule is None:
            st.error("Failed to load schedule.")
            return

        # -------------------------
        # Patient Info
        # -------------------------
        st.subheader("Patient Information")
        st.write(f"**Name:** {schedule.get('name', '')}")
        st.write(f"**DOB:** {schedule.get('dob', '')}")
        st.write(f"**Payer:** {schedule.get('payer_name', '')}")

        st.write("---")

        # -------------------------
        # Appointments
        # -------------------------
        st.subheader("Upcoming Appointments")

        selected_appt = None

        appointments = schedule.get("appointments", [])
        if appointments:
            df_appts = pd.DataFrame(appointments)
            st.dataframe(df_appts, use_container_width=True)

            for appt in appointments:
                with st.expander(f"{appt.get('date')} — {appt.get('provider')}"):
                    st.write(f"**Time:** {appt.get('time')}")
                    st.write(f"**Provider:** {appt.get('provider')}")
                    st.write(f"**Notes:** {appt.get('notes')}")

                    st.write("### Planned Treatments")
                    df_treat = pd.DataFrame(appt.get("treatments", []))
                    st.dataframe(df_treat, use_container_width=True)

                    if st.button(f"Edit Appointment {appt.get('id')}", key=f"edit_{appt.get('id')}"):
                        selected_appt = appt

                    if st.button(f"Delete Appointment {appt.get('id')}", key=f"delete_{appt.get('id')}"):
                        if delete_appointment(patient_id, appt.get("id"), token):
                            st.success("Appointment deleted.")
                            st.rerun()
                        else:
                            st.error("Failed to delete appointment.")
        else:
            st.info("No upcoming appointments.")

        st.write("---")

        # -------------------------
        # Create or Edit Appointment
        # -------------------------
        st.subheader("Create or Edit Appointment")

        appt_to_save = appointment_form(existing=selected_appt)

        if appt_to_save:
            result = save_appointment(patient_id, appt_to_save, token)
            if result is None:
                st.error("Failed to save appointment.")
            else:
                st.success("Appointment saved successfully!")
                st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
