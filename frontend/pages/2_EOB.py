import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

from frontend.config import API_URL

BASE_URL = API_URL

st.set_page_config(
    page_title="EOB Extractor",
    layout="wide"
)

st.title("📑 EOB Extractor")

# Login Required
if "username" not in st.session_state:

    st.error("Please log in first.")

    st.stop()

# Active Subscription Required
subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

st.markdown("---")

uploaded = st.file_uploader(
    "Upload EOB Document",
    type=["pdf", "png", "jpg", "jpeg"]
)

if uploaded:

    st.info(
        f"Selected File: {uploaded.name}"
    )

    files = {
        "file": (
            uploaded.name,
            uploaded.read(),
            "application/pdf"
        )
    }

    if st.button(
        "🚀 Process EOB",
        use_container_width=True
    ):

        try:

            with st.spinner(
                "Processing EOB..."
            ):

                response = requests.post(
                    f"{BASE_URL}/eob/upload",
                    params={
                        "username": st.session_state.get(
                            "username"
                        )
                    },
                    files=files,
                    timeout=120
                )

            if response.status_code == 200:

                st.success(
                    "✅ EOB processed successfully."
                )

                try:

                    result = response.json()

                    st.subheader(
                        "Extraction Results"
                    )

                    st.json(result)

                except Exception:

                    st.text(
                        response.text
                    )

            else:

                st.error(
                    f"Upload failed ({response.status_code})"
                )

                st.text(
                    response.text
                )

        except Exception as e:

            st.error(
                f"Processing Error: {str(e)}"
            )

else:

    st.info(
        "Upload an EOB PDF or image to begin."
    )

st.markdown("---")

st.info(
    "An active subscription is required to process EOB files."
)