import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_locations(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/locations", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def save_location(location, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/locations/save", json=location, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def delete_location(location_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/locations/{location_id}", headers=headers)
    return r.status_code == 200

def get_location_overview(location_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/locations/{location_id}/overview", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# LOCATION FORM
# -------------------------
def location_form(existing=None):
    st.subheader("Location Editor")

    loc = {}

    loc["id"] = existing.get("id") if existing else None

    loc["name"] = st.text_input(
        "Location Name",
        value=existing.get("name", "") if existing else ""
    )

    loc["address"] = st.text_input(
        "Address",
        value=existing.get("address", "") if existing else ""
    )

    loc["phone"] = st.text_input(
        "Phone Number",
        value=existing.get("phone", "") if existing else ""
    )

    loc["manager"] = st.text_input(
        "Location Manager",
        value=existing.get("manager", "") if existing else ""
    )

    loc["notes"] = st.text_area(
        "Notes",
        value=existing.get("notes", "") if existing else ""
    )

    if st.button("Save Location"):
        return loc

    return None

# -------------------------
# MAIN PAGE
# -------------------------
def location_manager_page(token):
    st.title("🏢 Multi-Location Practice Manager")

    locations = get_locations(token)

    if locations is None:
        st.error("Failed to load locations.")
        return

    st.subheader("Existing Locations")

    selected_location = None

    df = pd.DataFrame(locations)
    st.dataframe(df, use_container_width=True)

    for loc in locations:
        with st.expander(f"{loc.get('name')} — {loc.get('address')}"):
            st.write(f"**Phone:** {loc.get('phone')}")
            st.write(f"**Manager:** {loc.get('manager')}")
            st.write(f"**Notes:** {loc.get('notes')}")

            if st.button(f"View Overview {loc.get('id')}", key=f"view_{loc.get('id')}"):
                overview = get_location_overview(loc.get("id"), token)
                if overview:
                    st.write("### Location Overview")
                    st.write(f"**Total Claims:** {overview.get('total_claims')}")
                    st.write(f"**Total Patients:** {overview.get('total_patients')}")
                    st.write(f"**Inventory Items:** {overview.get('inventory_count')}")
                    st.write(f"**Staff Count:** {overview.get('staff_count')}")
                    st.write(f"**Monthly Production:** ${overview.get('monthly_production'):,.2f}")
                else:
                    st.error("Failed to load overview.")

            if st.button(f"Edit Location {loc.get('id')}", key=f"edit_{loc.get('id')}"):
                selected_location = loc

            if st.button(f"Delete Location {loc.get('id')}", key=f"delete_{loc.get('id')}"):
                if delete_location(loc.get("id"), token):
                    st.success("Location deleted.")
                    st.rerun()
                else:
                    st.error("Failed to delete location.")

    st.write("---")

    st.subheader("Create or Edit Location")

    loc_to_save = location_form(existing=selected_location)

    if loc_to_save:
        result = save_location(loc_to_save, token)
        if result is None:
            st.error("Failed to save location.")
        else:
            st.success("Location saved successfully!")
            st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
