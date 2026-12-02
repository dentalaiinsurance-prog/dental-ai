import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
import requests

from frontend.utils.subscription_guard import (
    require_active_subscription
)

from frontend.config import API_URL

BASE_URL = API_URL

st.set_page_config(
    page_title="OCR Scanner",
    layout="wide"
)

st.title("📄 OCR Scanner")

# Login Required
if "username" not in st.session_state:

    st.error("Please login first.")

    st.stop()

# Active Subscription Required
subscription = require_active_subscription()

st.success(
    f"✅ Subscription Active ({subscription.get('plan_name', 'Professional')})"
)

st.write(
    "Upload a PDF, PNG, JPG, or JPEG file and extract text using the OCR service."
)

st.markdown("---")

uploaded = st.file_uploader(
    "Choose a document",
    type=["pdf", "png", "jpg", "jpeg"]
)

if uploaded:

    st.info(
        f"Selected File: {uploaded.name}"
    )

    if st.button(
        "🚀 Run OCR",
        use_container_width=True
    ):

        files = {
            "file": (
                uploaded.name,
                uploaded.read(),
                uploaded.type
            )
        }

        try:

            with st.spinner(
                "Processing document..."
            ):

                response = requests.post(
                    f"{BASE_URL}/ocr/extract",
                    files=files,
                    timeout=120
                )

            if response.status_code == 200:

                result = response.json()

                st.success(
                    "OCR completed successfully."
                )

                st.subheader(
                    "OCR Results"
                )

                st.json(result)

                if (
                    isinstance(result, dict)
                    and "text" in result
                ):

                    st.subheader(
                        "Extracted Text"
                    )

                    st.text_area(
                        "OCR Output",
                        result["text"],
                        height=400
                    )

            else:

                st.error(
                    f"OCR request failed ({response.status_code})"
                )

                st.code(
                    response.text
                )

        except Exception as e:

            st.error(
                "Unable to connect to OCR service."
            )

            st.code(
                str(e)
            )

else:

    st.info(
        "Upload a document to begin OCR processing."
    )

st.markdown("---")

st.info(
    "🔒 OCR processing requires an active subscription."
)