import streamlit as st
import requests
import time

BACKEND_URL = "http://backend:8000"

st.title("Queue Analytics")

st.subheader("Dead Letter Queue Size")

try:
    dlq_items = requests.get(f"{BACKEND_URL}/dlq/list").json().get("dead_letter_queue", [])
    dlq_count = len(dlq_items)
    st.metric(label="DLQ Count", value=dlq_count)
except Exception as e:
    st.error(f"Error loading DLQ: {e}")
    dlq_items = []
    dlq_count = 0

st.divider()

st.subheader("Recent Failed Claims")

if dlq_items:
    for item in dlq_items[:10]:
        st.error(item)
else:
    st.success("No failed claims")

st.divider()

st.subheader("Queue Health Score")

# Simple scoring:
# 100 = empty DLQ
# 80 = 1–3 failed claims
# 50 = 4–10 failed claims
# 20 = more than 10 failed claims

if dlq_count == 0:
    score = 100
elif dlq_count <= 3:
    score = 80
elif dlq_count <= 10:
    score = 50
else:
    score = 20

st.metric(label="Health Score", value=score)

st.divider()

st.subheader("Auto‑Refresh")

refresh_rate = st.slider("Refresh every X seconds", 5, 60, 10)

if st.button("Start Auto‑Refresh"):
    placeholder = st.empty()
    while True:
        try:
            dlq_items = requests.get(f"{BACKEND_URL}/dlq/list").json().get("dead_letter_queue", [])
            dlq_count = len(dlq_items)
            score = (
                100 if dlq_count == 0 else
                80 if dlq_count <= 3 else
                50 if dlq_count <= 10 else
                20
            )
            placeholder.metric(label="Health Score", value=score)
        except:
            placeholder.error("Error refreshing")
        time.sleep(refresh_rate)
