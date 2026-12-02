import streamlit as st
from api import check_rules

def render():
    st.title("⚙️ Rules Engine")

    st.write("Evaluate claim rules using the backend rules engine.")

    claim_id = st.text_input("Claim ID", "123")
    procedures = st.text_input("Procedures (comma-separated)", "D1110, D2740")
    amount = st.number_input("Claim Amount", min_value=0.0, value=150.00)

    if st.button("Run Rules Check"):
        proc_list = [p.strip() for p in procedures.split(",")]

        result = check_rules(claim_id, proc_list, amount)

        st.subheader("Rules Engine Result")
        st.json(result)
