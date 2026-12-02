import streamlit as st
import requests
import pandas as pd
import altair as alt
import time

BACKEND_URL = "http://backend:8000"

st.title("Queue Performance Charts")

st.subheader("DLQ Size Over Time")

# Storage for time‑series
if "dlq_history" not in st.session_state:
    st.session_state["dlq_history"] = []

# Fetch current DLQ count
try:
    dlq_items = requests.get(f"{BACKEND_URL}/dlq/list").json().get("dead_letter_queue", [])
    dlq_count = len(dlq_items)
except Exception as e:
    st.error(f"Error loading DLQ: {e}")
    dlq_items = []
    dlq_count = 0

# Append to history
timestamp = time.strftime("%H:%M:%S")
st.session_state["dlq_history"].append({"time": timestamp, "count": dlq_count})

# Convert to DataFrame
df = pd.DataFrame(st.session_state["dlq_history"])

# Chart
if len(df) > 1:
    chart = (
        alt.Chart(df)
        .mark_line(point=True)
        .encode(
            x="time",
            y="count",
            tooltip=["time", "count"]
        )
        .properties(height=300)
    )
    st.altair_chart(chart, use_container_width=True)
else:
    st.info("Waiting for more data points...")

st.divider()

st.subheader("DLQ Breakdown")

if dlq_items:
    st.write(f"Total Failed Claims: {dlq_count}")
    st.json(dlq_items)
else:
    st.success("DLQ is empty")

st.divider()

st.subheader("Auto‑Refresh Charts")

refresh_rate = st.slider("Refresh every X seconds", 5, 60, 10)

if st.button("Start Auto‑Refresh"):
    placeholder = st.empty()
    while True:
        try:
            dlq_items = requests.get(f"{BACKEND_URL}/dlq/list").json().get("dead_letter_queue", [])
            dlq_count = len(dlq_items)
            timestamp = time.strftime("%H:%M:%S")

            st.session_state["dlq_history"].append({"time": timestamp, "count": dlq_count})
            df = pd.DataFrame(st.session_state["dlq_history"])

            chart = (
                alt.Chart(df)
                .mark_line(point=True)
                .encode(
                    x="time",
                    y="count",
                    tooltip=["time", "count"]
                )
                .properties(height=300)
            )

            placeholder.altair_chart(chart, use_container_width=True)

        except Exception as e:
            placeholder.error(f"Error refreshing: {e}")

        time.sleep(refresh_rate)
