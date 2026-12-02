import streamlit as st
from api import analyze_carrier

def render():
    st.title("🏦 Carrier Analyzer")

    st.write("Analyze payer behavior, denial patterns, and financial trends.")

    payer_name = st.text_input("Enter Payer Name", "Delta Dental")

    if st.button("Analyze Carrier"):
        result = analyze_carrier(payer_name)

        if "error" in result:
            st.error(result["error"])
            return

        # -------------------------
        # Overview Card
        # -------------------------
        st.subheader("Carrier Overview")

        st.markdown(
            f"""
            <div style="
                padding: 14px;
                margin-bottom: 12px;
                border-left: 6px solid #2E86C1;
                background-color: #EBF5FB;
                border-radius: 6px;
            ">
                <strong>Payer:</strong> {result['payer']}<br>
                <strong>Denial Rate:</strong> {result['denial_rate'] * 100:.2f}%<br>
                <strong>Avg Turnaround:</strong> {result['turnaround_days']} days<br>
                <strong>Underpayment Frequency:</strong> {result['underpayment_frequency'] * 100:.2f}%<br>
            </div>
            """,
            unsafe_allow_html=True
        )

        # -------------------------
        # Top Denial Reasons
        # -------------------------
        st.subheader("Top Denial Reasons")

        for reason in result["top_denial_reasons"]:
            st.markdown(
                f"""
                <div style="
                    padding: 10px;
                    margin-bottom: 8px;
                    border-left: 6px solid #C0392B;
                    background-color: #FDEDEC;
                    border-radius: 6px;
                ">
                    <strong>{reason['reason']}:</strong> {reason['count']} occurrences
                </div>
                """,
                unsafe_allow_html=True
            )

        # -------------------------
        # Trend Insights
        # -------------------------
        st.subheader("Behavior Trends")

        for trend in result["behavior_trends"]:
            st.markdown(
                f"""
                <div style="
                    padding: 10px;
                    margin-bottom: 8px;
                    border-left: 6px solid #8E44AD;
                    background-color: #F5EEF8;
                    border-radius: 6px;
                ">
                    <strong>{trend['label']}:</strong> {trend['value']}
                </div>
                """,
                unsafe_allow_html=True
            )
