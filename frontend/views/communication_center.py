import streamlit as st
import pandas as pd
from api import send_message, get_message_history, send_bulk_messages

def render():
    st.title("📨 Patient Communication Center")

    st.write("Send messages, reminders, balance notices, and claim updates to patients.")

    st.subheader("Send Message to a Patient")

    patient_id = st.text_input("Patient ID")
    channel = st.selectbox("Channel", ["SMS", "Email", "Portal"])
    subject = st.text_input("Subject")
    message = st.text_area("Message")

    if st.button("Send Message"):
        if not patient_id or not message:
            st.error("Patient ID and message are required.")
            return

        payload = {
            "patient_id": patient_id,
            "channel": channel,
            "subject": subject,
            "message": message
        }

        with st.spinner("Sending message..."):
            result = send_message(payload)

        if "error" in result:
            st.error(result["error"])
        else:
            st.success("Message sent successfully!")

    st.write("---")

    st.subheader("Message History")

    hist_patient_id = st.text_input("Patient ID for History")

    if st.button("Load History"):
        if not hist_patient_id:
            st.error("Patient ID required.")
            return

        with st.spinner("Loading history..."):
            history = get_message_history(hist_patient_id)

        if "error" in history:
            st.error(history["error"])
            return

        df = pd.DataFrame(history.get("messages", []))
        st.dataframe(df, use_container_width=True)

    st.write("---")

    st.subheader("Bulk Messaging Campaign")

    bulk_subject = st.text_input("Campaign Subject")
    bulk_message = st.text_area("Campaign Message")

    if st.button("Send Bulk Campaign"):
        if not bulk_message:
            st.error("Message required.")
            return

        payload = {
            "subject": bulk_subject,
            "message": bulk_message
        }

        with st.spinner("Sending bulk messages..."):
            result = send_bulk_messages(payload)

        if "error" in result:
            st.error(result["error"])
        else:
            st.success("Bulk messages sent!")
            st.json(result)
