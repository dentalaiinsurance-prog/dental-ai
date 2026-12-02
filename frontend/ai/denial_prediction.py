import streamlit as st
import requests
import pandas as pd

from frontend.utils.subscription_guard import (
    require_active_subscription
)

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------

def predict_denial(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}

    r = requests.get(
        f"{API_BASE}/ai/denial/{claim_id}",
        headers=headers
    )

    if r.status_code != 200:
        return None

    return r.json()


def get_risk_factors(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}

    r = requests.get(
        f"{API_BASE}/ai/denial/{claim_id}/factors",
        headers=headers
    )

    if r.status_code != 200:
        return None

    return r.json()


def get_recommendations(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}

    r = requests.get(
        f"{API_BASE}/ai/denial/{claim_id}/recommendations",
        headers=headers
    )

    if r.status_code != 200:
        return None

    return r.json()


# -------------------------
# MAIN PAGE
# -------------------------

def denial_prediction_page(token):

    subscription = require_active_subscription()

    st.success(
        f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
    )

    st.title("🔮 Automated Denial Prediction AI")

    claim_id = st.text_input(
        "Enter Claim ID"
    )

    if not claim_id:
        return

    if st.button(
        "Predict Denial Risk"
    ):

        with st.spinner(
            "Analyzing claim with AI..."
        ):

            prediction = predict_denial(
                claim_id,
                token
            )

        if prediction is None:

            st.error(
                "Failed to predict denial."
            )

            return

        st.subheader(
            "Denial Prediction Result"
        )

        risk = prediction.get(
            "risk_score",
            0
        )

        risk_label = prediction.get(
            "risk_label",
            "Unknown"
        )

        st.metric(
            "Denial Risk Score",
            f"{risk} / 100"
        )

        st.metric(
            "Risk Level",
            risk_label
        )

        st.write("---")

        # -------------------------
        # Risk Factors
        # -------------------------

        st.subheader(
            "Risk Factors Identified"
        )

        factors = get_risk_factors(
            claim_id,
            token
        )

        if factors:

            df_factors = pd.DataFrame(
                factors
            )

            st.dataframe(
                df_factors,
                use_container_width=True
            )

        else:

            st.info(
                "No risk factors returned."
            )

        st.write("---")

        # -------------------------
        # Recommendations
        # -------------------------

        st.subheader(
            "AI Recommendations"
        )

        recs = get_recommendations(
            claim_id,
            token
        )

        if recs:

            for r in recs:

                st.write(
                    f"• {r}"
                )

        else:

            st.info(
                "No recommendations available."
            )

        st.write("---")

        # -------------------------
        # Auto-Fix Suggestions
        # -------------------------

        st.subheader(
            "Auto-Fix Suggestions"
        )

        if prediction.get(
            "auto_fix_suggestions"
        ):

            for fix in prediction[
                "auto_fix_suggestions"
            ]:

                st.write(
                    f"🔧 {fix}"
                )

        else:

            st.info(
                "No auto-fix suggestions."
            )

    if st.button(
        "⬅️ Back to Claim Overview"
    ):

        st.session_state[
            "page"
        ] = "Claim Overview"