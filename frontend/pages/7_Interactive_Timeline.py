import streamlit as st
import requests

API = "http://localhost:8000"

st.set_page_config(page_title="Interactive Claim Timeline", layout="wide")
st.title("🕒 Interactive Claim Timeline")

procedure_code = st.text_input("Procedure Code")

if st.button("📌 Load Timeline"):
    timeline = requests.get(API + f"/timeline/{procedure_code}").json()

    if not timeline:
        st.warning("No timeline found for this procedure code.")
    else:
        for event in timeline:
            st.subheader(f"{event['timestamp']} — {event['type'].replace('_', ' ').title()}")
            st.json(event["details"])
