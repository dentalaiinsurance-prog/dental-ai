import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"


def send_message(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/messages/send", headers=headers, json=payload)
    return r.status_code == 200


def get_claim_thread(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/messages/thread/{claim_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_user_messages(user_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/messages/user/{user_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def internal_messaging_page(token):
    st.title("💬 Internal Messaging & Claim Threads")

    mode = st.radio("View messages by:", ["Claim Thread", "My Messages"])

    # -------------------------
    # Claim Thread Mode
    # -------------------------
    if mode == "Claim Thread":
        claim_id = st.text_input("Enter Claim ID")

        if claim_id:
            thread = get_claim_thread(claim_id, token)

            if thread is None:
                st.info("No messages for this claim yet.")
            else:
                st.subheader("Claim Message Thread")

                for msg in thread:
                    with st.expander(f"{msg['timestamp']} — {msg['sender']}"):
                        st.write(msg["message"])
                        if msg.get("attachment"):
                            st.write("### Attachment")
                            st.download_button(
                                "Download Attachment",
                                base64.b64decode(msg["attachment"]["base64"]),
                                file_name=msg["attachment"]["filename"],
                                mime=msg["attachment"]["content_type"]
                            )

            st.write("---")

            # Send new message
            st.subheader("Send Message")

            message_text = st.text_area("Message", height=150)
            attachment = st.file_uploader("Attach File (optional)", type=["pdf", "jpg", "jpeg", "png"])

            if st.button("Send"):
                payload = {
                    "claim_id": claim_id,
                    "message": message_text,
                    "attachment": None
                }

                if attachment:
                    encoded = base64.b64encode(attachment.read()).decode("utf-8")
                    payload["attachment"] = {
                        "filename": attachment.name,
                        "content_type": attachment.type,
                        "base64": encoded
                    }

                if send_message(payload, token):
                    st.success("Message sent.")
                else:
                    st.error("Failed to send message.")

    # -------------------------
    # My Messages Mode
    # -------------------------
    else:
        user_id = st.text_input("Enter Your User ID")

        if user_id:
            messages = get_user_messages(user_id, token)

            if messages is None or len(messages) == 0:
                st.info("No messages found.")
                return

            st.subheader("My Messages")

            for msg in messages:
                with st.expander(f"{msg['timestamp']} — Claim {msg['claim_id']}"):
                    st.write(f"**From:** {msg['sender']}")
                    st.write(msg["message"])

                    if msg.get("attachment"):
                        st.write("### Attachment")
                        st.download_button(
                            "Download Attachment",
                            base64.b64decode(msg["attachment"]["base64"]),
                            file_name=msg["attachment"]["filename"],
                            mime=msg["attachment"]["content_type"]
                        )
