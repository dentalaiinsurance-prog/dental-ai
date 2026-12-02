import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

from frontend.config import API_URL

API = API_URL

st.set_page_config(
    page_title="Auto Submission Engine",
    layout="wide"
)

st.title("📨 Auto Submission Engine")

# Login Required
if "username" not in st.session_state:

    st.error("Please login first.")

    st.stop()

# Active Subscription Required
subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

st.markdown("---")

# ---------------------------------------------------------
# SUBMIT CLAIM
# ---------------------------------------------------------

st.header("Submit Claim")

claim_id = st.text_input(
    "Claim ID",
    value=""
)

if st.button(
    "🚀 Submit Claim",
    use_container_width=True
):

    if not claim_id:

        st.warning(
            "Please enter a Claim ID."
        )

    else:

        try:

            response = requests.post(
                f"{API}/submission/submit/{claim_id}",
                timeout=30
            )

            if response.status_code == 200:

                st.success(
                    "Claim submitted successfully."
                )

                try:
                    st.json(response.json())
                except Exception:
                    st.write(response.text)

            else:

                st.error(
                    f"Submission failed ({response.status_code})"
                )

                st.text(response.text)

        except Exception as e:

            st.error(
                f"Submission Error: {str(e)}"
            )

st.markdown("---")

# ---------------------------------------------------------
# CHECK CLAIM STATUS
# ---------------------------------------------------------

st.header("Check Submission Status")

status_claim_id = st.text_input(
    "Claim ID For Status Check",
    value=""
)

if st.button(
    "🔍 Check Status",
    use_container_width=True
):

    if not status_claim_id:

        st.warning(
            "Please enter a Claim ID."
        )

    else:

        try:

            response = requests.get(
                f"{API}/submission/status/{status_claim_id}",
                timeout=30
            )

            if response.status_code == 200:

                st.success(
                    "Status retrieved successfully."
                )

                try:
                    st.json(response.json())
                except Exception:
                    st.write(response.text)

            else:

                st.warning(
                    f"No status found ({response.status_code})"
                )

        except Exception as e:

            st.error(
                f"Status Check Error: {str(e)}"
            )

st.markdown("---")

st.info(
    "This feature requires an active subscription."
)