import streamlit as st
import requests

from frontend.config import API_URL

API = API_URL

st.set_page_config(
    page_title="Dashboard",
    layout="wide"
)

st.title("Dashboard")

try:
    claims = requests.get(
        f"{API}/claims/"
    ).json()
except:
    claims = []

total_claims = len(claims)

col1, col2, col3 = st.columns(3)

col1.metric("Total Claims", total_claims)
col2.metric("Submitted Claims", total_claims)
col3.metric("Open Appeals", total_claims)

st.markdown("---")

st.subheader("Recent Claims")

if claims:
    st.dataframe(claims)
else:
    st.info("No claims found.")

st.markdown("---")

st.subheader("Quick Actions")

st.write("• Claim Explorer")
st.write("• Underpayment Review")
st.write("• Denial Prediction")
st.write("• Auto Submission")
st.write("• Payer Response")