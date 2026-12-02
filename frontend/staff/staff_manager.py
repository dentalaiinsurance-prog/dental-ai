import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_staff(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/staff", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def save_staff(staff, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/staff/save", json=staff, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def delete_staff(staff_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/staff/{staff_id}", headers=headers)
    return r.status_code == 200

# -------------------------
# STAFF FORM
# -------------------------
def staff_form(existing=None):
    st.subheader("Staff Editor")

    staff = {}

    staff["id"] = existing.get("id") if existing else None

    staff["name"] = st.text_input(
        "Full Name",
        value=existing.get("name", "") if existing else ""
    )

    staff["email"] = st.text_input(
        "Email",
        value=existing.get("email", "") if existing else ""
    )

    staff["role"] = st.selectbox(
        "Role",
        ["Admin", "Billing", "Front Desk", "Assistant", "Hygienist", "Dentist"],
        index=["Admin", "Billing", "Front Desk", "Assistant", "Hygienist", "Dentist"].index(
            existing.get("role", "Admin")
        ) if existing else 0
    )

    staff["location"] = st.text_input(
        "Location (optional)",
        value=existing.get("location", "") if existing else ""
    )

    staff["permissions"] = st.multiselect(
        "Permissions",
        [
            "View Claims",
            "Edit Claims",
            "Submit Claims",
            "View EOBs",
            "Manage Contracts",
            "Manage Inventory",
            "View Analytics",
            "Manage Staff",
            "Clinical Charting",
            "Treatment Planning",
            "Imaging Viewer"
        ],
        default=existing.get("permissions", []) if existing else []
    )

    staff["notes"] = st.text_area(
        "Notes",
        value=existing.get("notes", "") if existing else ""
    )

    if st.button("Save Staff"):
        return staff

    return None

# -------------------------
# MAIN PAGE
# -------------------------
def staff_manager_page(token):
    st.title("👥 Staff & Role Management")

    staff_list = get_staff(token)

    if staff_list is None:
        st.error("Failed to load staff list.")
        return

    st.subheader("Current Staff")

    selected_staff = None

    df = pd.DataFrame(staff_list)
    st.dataframe(df, use_container_width=True)

    for staff in staff_list:
        with st.expander(f"{staff.get('name')} — {staff.get('role')}"):
            st.write(f"**Email:** {staff.get('email')}")
            st.write(f"**Location:** {staff.get('location')}")
            st.write(f"**Permissions:** {', '.join(staff.get('permissions', []))}")
            st.write(f"**Notes:** {staff.get('notes')}")

            if st.button(f"Edit {staff.get('id')}", key=f"edit_{staff.get('id')}"):
                selected_staff = staff

            if st.button(f"Delete {staff.get('id')}", key=f"delete_{staff.get('id')}"):
                if delete_staff(staff.get("id"), token):
                    st.success("Staff deleted.")
                    st.rerun()
                else:
                    st.error("Failed to delete staff.")

    st.write("---")

    st.subheader("Create or Edit Staff")

    staff_to_save = staff_form(existing=selected_staff)

    if staff_to_save:
        result = save_staff(staff_to_save, token)
        if result is None:
            st.error("Failed to save staff.")
        else:
            st.success("Staff saved successfully!")
            st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
