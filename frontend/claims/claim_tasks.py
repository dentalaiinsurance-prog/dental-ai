import streamlit as st
import requests
from datetime import datetime

API_BASE = "http://localhost:8000"


def get_tasks(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim-tasks/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def add_task(claim_id, title, description, due_date, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "title": title,
        "description": description,
        "due_date": due_date
    }
    r = requests.post(f"{API_BASE}/claim-tasks/{claim_id}/add", headers=headers, json=payload)
    return r.status_code == 200


def complete_task(task_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/claim-tasks/complete/{task_id}", headers=headers)
    return r.status_code == 200


def claim_tasks_page(token):
    st.title("Claim Tasks")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    st.subheader("Add Task")

    title = st.text_input("Task Title")
    description = st.text_area("Task Description")
    due_date = st.date_input("Due Date", datetime.now()).strftime("%Y-%m-%d")

    if st.button("Create Task"):
        if add_task(claim_id, title, description, due_date, token):
            st.success("Task created successfully.")
        else:
            st.error("Failed to create task.")

    st.subheader("Existing Tasks")

    tasks = get_tasks(claim_id, token)

    if tasks is None or len(tasks) == 0:
        st.info("No tasks found for this claim.")
        return

    for task in tasks:
        status_label = "Completed" if task["status"] == "completed" else "Open"
        with st.expander(f"{task['title']} — {status_label} — Due {task['due_date']}"):
            st.write(f"**Created By:** {task.get('user_name', 'N/A')}")
            st.write(f"**Description:** {task['description']}")
            st.write(f"**Created At:** {task['created_at']}")

            if task["status"] != "completed":
                if st.button(f"Mark Complete (Task {task['id']})", key=f"complete_{task['id']}"):
                    if complete_task(task["id"], token):
                        st.success("Task marked as completed.")
                    else:
                        st.error("Failed to complete task.")
