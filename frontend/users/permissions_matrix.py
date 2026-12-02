import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"


def get_permissions_matrix(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/permissions/matrix", headers=headers)
    return r.json() if r.status_code == 200 else None


def update_permissions(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/permissions/update", headers=headers, json=payload)
    return r.status_code == 200


def permissions_matrix_page(token):
    st.title("🔐 Permissions Matrix")

    matrix = get_permissions_matrix(token)
    if matrix is None:
        st.error("Unable to load permissions matrix.")
        return

    roles = matrix["roles"]
    permissions = matrix["permissions"]

    st.subheader("Role Permissions Overview")

    # Build a table-like view
    table_data = []
    for role in roles:
        row = {"role": role["name"]}
        for perm in permissions:
            row[perm] = role["permissions"].get(perm, False)
        table_data.append(row)

    df = pd.DataFrame(table_data)
    st.dataframe(df, use_container_width=True)

    st.write("---")

    # -------------------------
    # Edit Permissions
    # -------------------------
    st.subheader("Edit Role Permissions")

    selected_role = st.selectbox("Select Role", [r["name"] for r in roles])

    role_obj = next(r for r in roles if r["name"] == selected_role)

    updated_permissions = {}

    for perm in permissions:
        current_value = role_obj["permissions"].get(perm, False)
        updated_permissions[perm] = st.checkbox(
            perm.replace("_", " ").title(),
            value=current_value,
            key=f"{selected_role}_{perm}"
        )

    if st.button("Save Permissions"):
        payload = {
            "role": selected_role,
            "permissions": updated_permissions
        }
        if update_permissions(payload, token):
            st.success("Permissions updated successfully.")
        else:
            st.error("Failed to update permissions.")
