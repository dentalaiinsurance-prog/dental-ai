import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_notes(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim-notes/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def add_note(claim_id, note_type, content, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "note_type": note_type,
        "content": content
    }
    r = requests.post(f"{API_BASE}/claim-notes/{claim_id}/add", headers=headers, json=payload)
    return r.status_code == 200


def delete_note(note_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/claim-notes/delete/{note_id}", headers=headers)
    return r.status_code == 200


def claim_notes_page(token):
    st.title("Claim Notes")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    st.subheader("Add Note")

    note_type = st.selectbox("Note Type", ["internal", "external"])
    content = st.text_area("Note Content")

    if st.button("Add Note"):
        if add_note(claim_id, note_type, content, token):
            st.success("Note added successfully.")
        else:
            st.error("Failed to add note.")

    st.subheader("Existing Notes")

    notes = get_notes(claim_id, token)

    if notes is None or len(notes) == 0:
        st.info("No notes found for this claim.")
        return

    for note in notes:
        with st.expander(f"{note['timestamp']} — {note['note_type']}"):
            st.write(f"**Author:** {note.get('user_name', 'N/A')}")
            st.write(f"**Content:** {note['content']}")

            if st.button(f"Delete Note {note['id']}", key=f"del_{note['id']}"):
                if delete_note(note["id"], token):
                    st.success("Note deleted.")
                else:
                    st.error("Failed to delete note.")
