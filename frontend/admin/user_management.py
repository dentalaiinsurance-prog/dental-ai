import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_users(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/admin/users", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_user(email, name, role, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "email": email,
        "name": name,
        "role": role
    }
    r = requests.post(f"{API_BASE}/admin/users/create", headers=headers, json=payload)
    return r.status_code == 200


def toggle_user_status(user_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/admin/users/toggle/{user_id}", headers=headers)
    return r.status_code == 200


def user_management_page(token):
    st.title("Admin — User Management")

    st.subheader("Create User")

    email = st.text_input("Email")
    name = st.text_input("Name")
    role = st.selectbox("Role", ["admin", "billing", "provider", "viewer"])

    if st.button("Create User"):
        if create_user(email, name, role, token):
            st.success("User created successfully.")
        else:
            st.error("Failed to create user.")

    st.subheader("Existing Users")

    users = get_users(token)

    if users is None or len(users) == 0:
        st.info("No users found.")
        return

    for user in users:
        status_label = "Active" if user["active"] else "Inactive"
        with st.expander(f"{user['name']} — {user['email']} — {status_label}"):
            st.write(f"**Role:** {user['role']}")
            st.write(f"**Created At:** {user['created_at']}")

            if st.button(f"Toggle Status (User {user['id']})", key=f"toggle_{user['id']}"):
                if toggle_user_status(user["id"], token):
                    st.success("User status updated.")
                else:
                    st.error("Failed to update status.")
