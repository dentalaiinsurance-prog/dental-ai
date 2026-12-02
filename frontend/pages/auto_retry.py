import streamlit as st
import requests

BACKEND_URL = "http://backend:8000"

st.title("Auto‑Retry Failed Claims")

st.subheader("Dead Letter Queue")

try:
    dlq_items = requests.get(f"{BACKEND_URL}/dlq/list").json().get("dead_letter_queue", [])
except Exception as e:
    dlq_items = []
    st.error(f"Error loading DLQ: {e}")

if dlq_items:
    for item in dlq_items:
        st.error(f"Failed Claim: {item}")
else:
    st.success("No failed claims in DLQ")

st.divider()

st.subheader("Retry All Failed Claims")

if st.button("Retry DLQ"):
    if not dlq_items:
        st.info("DLQ is already empty")
    else:
        for claim_id in dlq_items:
            try:
                requests.post(f"{BACKEND_URL}/queue/enqueue/{claim_id}")
            except Exception as e:
                st.error(f"Error retrying {claim_id}: {e}")
        st.success("All DLQ claims re‑queued")

st.divider()

st.subheader("Clear DLQ")

if st.button("Clear DLQ"):
    try:
        r = requests.delete(f"{BACKEND_URL}/dlq/clear")
        if r.status_code == 200:
            st.success("DLQ cleared")
        else:
            st.error("Failed to clear DLQ")
    except Exception as e:
        st.error(f"Error: {e}")
