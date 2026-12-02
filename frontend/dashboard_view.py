import streamlit as st

def show_dashboard_view():
    """Main dashboard view for dental AI automation."""
    st.title("Dental AI Dashboard 🦷")
    st.info("Overview of claim processing, automation status, and performance metrics.")

    # Example metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Claims Processed", "1,248", "↑ 12%")
    with col2:
        st.metric("Automation Accuracy", "97.4%", "↑ 0.8%")
    with col3:
        st.metric("Underpayments Detected", "34", "↓ 3")

    st.subheader("Recent Activity")
    st.write("""
    - Claim #D12345 auto‑approved ✅  
    - Claim #D12346 flagged for manual review ⚠️  
    - Claim #D12347 payment verified 💰
    """)

    st.subheader("System Health")
    st.success("All services operational.")
    st.caption("Last updated: just now")
