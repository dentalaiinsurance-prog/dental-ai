import streamlit as st
import requests

BACKEND_URL = "http://backend:8000"

st.title("Queue Dashboard")

st.subheader("Queue Status")

# Dead Letter Queue
try:
    dlq = requests.get(f"{BACKEND_URL}/dlq/list").json().get("dead_letter_queue", [])
except:
    dlq = []
    st.error("Unable to load DLQ")

st.write("Dead Letter Queue:")
if dlq:
    for item in dlq:
        st.error(item)
else:
    st.success("DLQ is empty")

if st.button("Clear Dead Letter Queue"):
    try:
        r = requests.delete(f"{BACKEND_URL}/dlq/clear")
        if r.status_code == 200:
            st.success("DLQ cleared")
        else:
            st.error("Failed to clear DLQ")
    except Exception as e:
        st.error(f"Error: {e}")

st.divider()

st.subheader("Enqueue Claim")

claim_id = st.text_input("Claim ID")

if st.button("Add to Queue"):
    if claim_id.strip() == "":
        st.error("Claim ID required")
    else:
        try:
            r = requests.post(f"{BACKEND_URL}/queue/enqueue/{claim_id}")
            if r.status_code == 200:
                st.success(f"Claim {claim_id} added to queue")
            else:
                st.error("Failed to enqueue claim")
        except Exception as e:
            st.error(f"Error: {e}")
