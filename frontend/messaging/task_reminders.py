import streamlit as st
import requests
from datetime import datetime, timedelta

API_BASE = "http://localhost:8000"


def get_tasks(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/tasks/list", headers=headers)
    return r.json() if r.status_code == 200 else None


def create_task(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/tasks/create", headers=headers, json=payload)
    return r.status_code == 200


def update_task_status(task_id, status, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(
        f"{API_BASE}/tasks/update_status",
        headers=headers,
        json={"task_id": task_id, "status": status}
    )
    return r.status_code == 200


def snooze_task(task_id, minutes, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(
        f"{API_BASE}/tasks/snooze",
        headers=headers,
        json={"task_id": task_id, "minutes": minutes}
    )
    return r.status_code == 200


def task_reminders_page(token):
    st.title("⏰ Task Reminders")

    # -------------------------
    # Task List
    # -------------------------
    st.subheader("My Tasks")

    tasks = get_tasks(token)

    if tasks is None or len(tasks) == 0:
        st.info("No tasks assigned.")
        return

    for t in tasks:
        status_icon = {
            "pending": "🟡",
            "completed": "🟢",
            "overdue": "🔴",
            "snoozed": "🔵"
        }.get(t["status"], "⚪")

        with st.expander(f"{status_icon} {t['title']} — Due {t['due_date']}"):
            st.write(f"**Task ID:** {t['task_id']}")
            st.write(f"**Assigned By:** {t['assigned_by']}")
            st.write(f"**Category:** {t['category']}")
            st.write(f"**Message:** {t['message']}")
            st.write(f"**Claim ID:** {t.get('claim_id', 'N/A')}")
            st.write(f"**Created:** {t['created_at']}")
            st.write(f"**Status:** {t['status']}")

            col1, col2, col3 = st.columns(3)

            if col1.button(f"Complete {t['task_id']}", key=f"complete_{t['task_id']}"):
                if update_task_status(t["task_id"], "completed", token):
                    st.success("Task completed.")
                else:
                    st.error("Failed to complete task.")

            snooze_minutes = col2.number_input(
                "Snooze (minutes)",
                min_value=5,
                max_value=1440,
                value=30,
                key=f"snooze_input_{t['task_id']}"
            )
            if col2.button(f"Snooze {t['task_id']}", key=f"snooze_{t['task_id']}"):
                if snooze_task(t["task_id"], snooze_minutes, token):
                    st.success("Task snoozed.")
                else:
                    st.error("Failed to snooze task.")

            if col3.button(f"Mark Overdue {t['task_id']}", key=f"overdue_{t['task_id']}"):
                if update_task_status(t["task_id"], "overdue", token):
                    st.success("Task marked overdue.")
                else:
                    st.error("Failed to update task.")
    
    st.write("---")

    # -------------------------
    # Create New Task
    # -------------------------
    st.subheader("Create New Task")

    title = st.text_input("Task Title")
    message = st.text_area("Task Description")
    category = st.selectbox(
        "Category",
        ["follow-up", "appeal", "rebill", "payment", "automation", "misc"]
    )
    claim_id = st.text_input("Claim ID (optional)")
    assigned_to = st.text_input("Assign To (User ID)")
    due_date = st.date_input("Due Date", datetime.now() + timedelta(days=1))

    if st.button("Create Task"):
        payload = {
            "title": title,
            "message": message,
            "category": category,
            "claim_id": claim_id or None,
            "assigned_to": assigned_to,
            "due_date": str(due_date)
        }
        if create_task(payload, token):
            st.success("Task created successfully.")
        else:
            st.error("Failed to create task.")
