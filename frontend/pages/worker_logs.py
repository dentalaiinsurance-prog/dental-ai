import streamlit as st
import subprocess

st.title("Worker Logs")

st.subheader("Live Worker Output")

try:
    process = subprocess.Popen(
        ["docker", "logs", "-f", "worker"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    log_area = st.empty()

    for line in process.stdout:
        log_area.text(line)

except Exception as e:
    st.error(f"Error loading logs: {e}")
