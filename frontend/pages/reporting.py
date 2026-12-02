import streamlit as st
import requests
import pandas as pd
import base64

from frontend.utils.subscription_guard import (
    require_active_subscription
)

from frontend.config import API_URL

REPORT_API = f"{API_URL}/reports"
PDF_API = f"{API_URL}/pdf"

st.set_page_config(
    page_title="Reporting Center",
    layout="wide"
)

st.title("📊 Reporting Center")

if "username" not in st.session_state:
    st.error("Please login first.")
    st.stop()

require_active_subscription()

USERNAME = st.session_state.get("username")

# =====================================================
# SUMMARY REPORT
# =====================================================

st.subheader("Summary Report")

summary = {}

try:

    summary = requests.get(
        f"{REPORT_API}/summary",
        params={
            "username": USERNAME
        }
    ).json()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Claims",
        summary.get("total_claims", 0)
    )

    col2.metric(
        "Submitted Claims",
        summary.get("submitted_claims", 0)
    )

    col3.metric(
        "Underpaid Claims",
        summary.get("underpaid_claims", 0)
    )

    col4.metric(
        "Open Responses",
        summary.get("open_responses", 0)
    )

except Exception as e:
    st.error(
        f"Summary Report Error: {e}"
    )

st.markdown("---")

# =====================================================
# CLAIM REPORT
# =====================================================

st.subheader("Claim Report")

claims = []

try:

    claims = requests.get(
        f"{REPORT_API}/claims",
        params={
            "username": USERNAME
        }
    ).json()

    if claims:

        df = pd.DataFrame(claims)

        st.dataframe(
            df,
            use_container_width=True
        )

        csv = df.to_csv(
            index=False
        )

        st.download_button(
            label="⬇ Download Claims CSV",
            data=csv,
            file_name="claims_report.csv",
            mime="text/csv"
        )

        if "status" in df.columns:

            st.subheader(
                "Claims by Status"
            )

            status_counts = (
                df["status"]
                .astype(str)
                .value_counts()
            )

            st.bar_chart(
                status_counts
            )

    else:

        st.info(
            "No claims available."
        )

except Exception as e:

    st.error(
        f"Claim Report Error: {e}"
    )

st.markdown("---")

# =====================================================
# EXECUTIVE REPORT
# =====================================================

st.subheader("Executive Report")

try:

    executive = requests.get(
        f"{REPORT_API}/executive",
        params={
            "username": USERNAME
        }
    ).json()

    st.json(executive)

except Exception as e:

    st.error(
        f"Executive Report Error: {e}"
    )

st.markdown("---")

# =====================================================
# PDF EXPORT
# =====================================================

st.subheader("PDF Export")

report_type = st.selectbox(
    "Select Report",
    [
        "Executive Report",
        "Claim Report"
    ]
)

if st.button(
    "Generate PDF"
):

    try:

        if report_type == "Executive Report":

            response = requests.post(
                f"{PDF_API}/executive-report",
                params={
                    "username": USERNAME
                },
                json=summary
            )

        else:

            if not claims:

                st.error(
                    "No claims available."
                )

                st.stop()

            response = requests.post(
                f"{PDF_API}/claim-report",
                params={
                    "username": USERNAME
                },
                json=claims[0]
            )

        pdf_data = response.json()

        pdf_bytes = base64.b64decode(
            pdf_data["pdf"]
        )

        st.success(
            "PDF Generated Successfully"
        )

        st.download_button(
            label="⬇ Download PDF",
            data=pdf_bytes,
            file_name=pdf_data["file_name"],
            mime="application/pdf"
        )

    except Exception as e:

        st.error(
            f"PDF Generation Error: {e}"
        )

st.markdown("---")

# =====================================================
# API STATUS
# =====================================================

st.subheader("API Status")

try:

    requests.get(
        f"{REPORT_API}/summary",
        params={
            "username": USERNAME
        },
        timeout=5
    )

    st.success(
        "✅ Reporting API Online"
    )

except Exception:

    st.error(
        "❌ Reporting API Offline"
    )