import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_roles(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/admin/roles", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_role(name, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"name": name}
    r = requests.post(f"{API_BASE}/admin/roles/create", headers=headers, json=payload)
    return r.status_code == 200


def add_permission(role_id, permission, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"permission": permission}
    r = requests.post(f"{API_BASE}/admin/roles/{role_id}/add-permission", headers=headers, json=payload)
    return r.status_code == 200


def remove_permission(role_id, permission, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"permission": permission}
    r = requests.post(f"{API_BASE}/admin/roles/{role_id}/remove-permission", headers=headers, json=payload)
    return r.status_code == 200


def role_management_page(token):
    st.title("Admin — Role & Permission Management")

    st.subheader("Create Role")
    role_name = st.text_input("Role Name")

    if st.button("Create Role"):
        if create_role(role_name, token):
            st.success("Role created successfully.")
        else:
            st.error("Failed to create role.")

    st.subheader("Existing Roles")

    roles = get_roles(token)

    if roles is None or len(roles) == 0:
        st.info("No roles found.")
        return

    for role in roles:
        with st.expander(f"Role: {role['name']} (ID: {role['id']})"):
            st.write("**Permissions:**")
            if len(role["permissions"]) == 0:
                st.info("No permissions assigned.")
            else:
                for perm in role["permissions"]:
                    st.write(f"- {perm}")

            st.write("---")
            st.write("**Add Permission**")
            new_perm = st.text_input(f"Permission for role {role['id']}", key=f"perm_add_{role['id']}")
            if st.button(f"Add Permission to {role['name']}", key=f"btn_add_{role['id']}"):
                if add_permission(role["id"], new_perm, token):
                    st.success("Permission added.")
                else:
                    st.error("Failed to add permission.")

            st.write("**Remove Permission**")
            remove_perm = st.text_input(f"Permission to remove for role {role['id']}", key=f"perm_remove_{role['id']}")
            if st.button(f"Remove Permission from {role['name']}", key=f"btn_remove_{role['id']}"):
                if remove_permission(role["id"], remove_perm, token):
                    st.success("Permission removed.")
                else:
                    st.error("Failed to remove permission.")
