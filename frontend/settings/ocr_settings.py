import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_ocr_settings(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/settings/ocr/get", headers=headers)
    return r.json() if r.status_code == 200 else None


def update_ocr_settings(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/settings/ocr/update", headers=headers, json=payload)
    return r.status_code == 200


def ocr_settings_page(token):
    st.title("🧠 OCR Settings")

    settings = get_ocr_settings(token)
    if settings is None:
        st.error("Unable to load OCR settings.")
        return

    st.subheader("OCR Engine")
    engine = st.selectbox(
        "OCR Engine",
        ["tesseract", "easyocr", "paddleocr"],
        index=["tesseract", "easyocr", "paddleocr"].index(settings.get("engine", "tesseract"))
    )

    st.write("---")

    st.subheader("Preprocessing Options")
    deskew = st.checkbox("Deskew Images", value=settings.get("deskew", True))
    denoise = st.checkbox("Denoise Images", value=settings.get("denoise", True))
    contrast = st.checkbox("Boost Contrast", value=settings.get("contrast", True))
    sharpen = st.checkbox("Sharpen Text Regions", value=settings.get("sharpen", False))

    st.write("---")

    st.subheader("OCR Sensitivity")
    confidence_threshold = st.slider(
        "Minimum OCR Confidence",
        min_value=0,
        max_value=100,
        value=settings.get("confidence_threshold", 75)
    )

    segmentation_mode = st.selectbox(
        "Page Segmentation Mode",
        ["auto", "single_column", "single_block", "sparse_text"],
        index=["auto", "single_column", "single_block", "sparse_text"].index(
            settings.get("segmentation_mode", "auto")
        )
    )

    st.write("---")

    st.subheader("Auto‑Tagging & Classification")
    auto_tagging = st.checkbox(
        "Enable Auto‑Tagging",
        value=settings.get("auto_tagging", True)
    )
    auto_classify = st.checkbox(
        "Enable Auto‑Document Classification",
        value=settings.get("auto_classify", True)
    )

    classification_keywords = st.text_area(
        "Classification Keywords (comma separated)",
        value=", ".join(settings.get("classification_keywords", []))
    )

    st.write("---")

    st.subheader("Retry & Error Handling")
    retry_attempts = st.number_input(
        "Retry Attempts",
        min_value=0,
        max_value=10,
        value=settings.get("retry_attempts", 2)
    )
    escalate_after = st.number_input(
        "Escalate After X Failures",
        min_value=1,
        max_value=10,
        value=settings.get("escalate_after", 3)
    )

    st.write("---")

    st.subheader("Logging")
    log_level = st.selectbox(
        "Log Verbosity",
        ["error", "warning", "info", "debug"],
        index=["error", "warning", "info", "debug"].index(settings.get("log_level", "info"))
    )

    if st.button("Save OCR Settings"):
        payload = {
            "engine": engine,
            "deskew": deskew,
            "denoise": denoise,
            "contrast": contrast,
            "sharpen": sharpen,
            "confidence_threshold": confidence_threshold,
            "segmentation_mode": segmentation_mode,
            "auto_tagging": auto_tagging,
            "auto_classify": auto_classify,
            "classification_keywords": [
                k.strip() for k in classification_keywords.split(",") if k.strip()
            ],
            "retry_attempts": retry_attempts,
            "escalate_after": escalate_after,
            "log_level": log_level
        }

        if update_ocr_settings(payload, token):
            st.success("OCR settings updated.")
        else:
            st.error("Failed to update OCR settings.")
