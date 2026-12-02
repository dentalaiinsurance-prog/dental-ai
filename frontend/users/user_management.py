import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_user_list(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/users/list", headers=headers)
    return r.json() if r.status_code == 200 else None


def create_user(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/users/create", headers=headers, json=payload)
    return r.status_code == 200


def update_role(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/users/update_role", headers=headers, json=payload)
    return r.status_code == 200


def activate_user(user_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/users/activate", headers=headers, json={"user_id": user_id})
    return r.status_code == 200


def deactivate_user(user_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/users/deactivate", headers=headers, json={"user_id": user_id})
    return r.status_code == 200


def user_management_page(token):
    st.title("👤 User Accounts & Role Management")

    # -------------------------
    # User List
    # -------------------------
    st.subheader("User List")

    users = get_user_list(token)
    if users is None:
        st.error("Unable to load users.")
        return

    for u in users:
        with st.expander(f"{u['name']} — {u['role']} — {'Active' if u['active'] else 'Inactive'}"):
            st.write(f"**User ID:** {u['user_id']}")
            st.write(f"**Email:** {u['email']}")
            st.write(f"**Role:** {u['role']}")
            st.write(f"**Active:** {u['active']}")
            st.write(f"**Last Login:** {u.get('last_login', 'N/A')}")

            # Activate / Deactivate
            if u["active"]:
                if st.button(f"Deactivate {u['name']}", key=f"deact_{u['user_id']}"):
                    if deactivate_user(u["user_id"], token):
                        st.success("User deactivated.")
                    else:
                        st.error("Failed to deactivate user.")
            else:
                if st.button(f"Activate {u['name']}", key=f"act_{u['user_id']}"):
                    if activate_user(u["user_id"], token):
                        st.success("User activated.")
                    else:
                        st.error("Failed to activate user.")

            # Update Role
            new_role = st.selectbox(
                f"Update Role for {u['name']}",
                ["admin", "manager", "billing", "frontdesk", "readonly"],
                key=f"role_{u['user_id']}"
            )
            if st.button(f"Save Role {u['name']}", key=f"save_role_{u['user_id']}"):
                payload = {"user_id": u["user_id"], "role": new_role}
                if update_role(payload, token):
                    st.success("Role updated.")
                else:
                    st.error("Failed to update role.")

    st.write("---")

    # -------------------------
    # Create New User
    # -------------------------
    st.subheader("Create New User")

    name = st.text_input("Name")
    email = st.text_input("Email")
    role = st.selectbox("Role", ["admin", "manager", "billing", "frontdesk", "readonly"])
    password = st.text_input("Temporary Password", type="password")

    if st.button("Create User"):
        payload = {
            "name": name,
            "email": email,
            "role": role,
            "password": password
        }
        if create_user(payload, token):
            st.success("User created successfully.")
        else:
            st.error("Failed to create user.")
