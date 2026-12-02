import streamlit as st
import requests

BACKEND_URL = "http://backend:8000"

st.title("Claim Queue Monitor")

st.subheader("Queued Claims")
try:
    r = requests.get(f"{BACKEND_URL}/dlq/list")
    dlq_items = r.json().get("dead_letter_queue", [])
except Exception as e:
    dlq_items = []
    st.error(f"Error loading DLQ: {e}")

try:
    q = requests.get(f"{BACKEND_URL}/queue/enqueue/test")  # dummy call to ensure backend reachable
except:
    pass

try:
    redis_view = requests.get(f"{BACKEND_URL}/dlq/list")
    dlq_items = redis_view.json().get("dead_letter_queue", [])
except:
    dlq_items = []

st.write("Dead Letter Queue Items:")
if dlq_items:
    for item in dlq_items:
        st.error(f"DLQ: {item}")
else:
    st.success("DLQ is empty")

if st.button("Clear DLQ"):
    try:
        r = requests.delete(f"{BACKEND_URL}/dlq/clear")
        if r.status_code == 200:
            st.success("DLQ cleared")
        else:
            st.error("Failed to clear DLQ")
    except Exception as e:
        st.error(f"Error: {e}")
