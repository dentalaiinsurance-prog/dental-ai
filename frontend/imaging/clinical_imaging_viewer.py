import streamlit as st
import requests
import pandas as pd
from PIL import Image
import io

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_images(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/imaging/{patient_id}/list", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def upload_image(patient_id, file_bytes, filename, token):
    headers = {"Authorization": f"Bearer {token}"}
    files = {"file": (filename, file_bytes, "application/octet-stream")}
    r = requests.post(f"{API_BASE}/imaging/{patient_id}/upload", files=files, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_image_file(image_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/imaging/file/{image_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.content

def save_annotation(image_id, annotation, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"annotation": annotation}
    r = requests.post(f"{API_BASE}/imaging/{image_id}/annotate", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def clinical_imaging_viewer_page(token):
    st.title("🖼️ Clinical Imaging Viewer")

    patient_id = st.text_input("Enter Patient ID")

    if not patient_id:
        return

    if st.button("Load Images"):
        with st.spinner("Loading images..."):
            images = get_images(patient_id, token)

        if images is None:
            st.error("Failed to load images.")
            return

        st.subheader("Uploaded Images")

        if not images:
            st.info("No images found for this patient.")
        else:
            df = pd.DataFrame(images)
            st.dataframe(df, use_container_width=True)

            for img in images:
                with st.expander(f"{img.get('type')} — {img.get('date')}"):
                    image_id = img.get("id")

                    file_bytes = get_image_file(image_id, token)
                    if file_bytes:
                        image = Image.open(io.BytesIO(file_bytes))
                        st.image(image, caption=f"Image ID: {image_id}", use_column_width=True)

                    st.write("### Annotation")
                    annotation = st.text_area(
                        "Add or update annotation",
                        value=img.get("annotation", "")
                    )

                    if st.button(f"Save Annotation {image_id}", key=f"annotate_{image_id}"):
                        result = save_annotation(image_id, annotation, token)
                        if result is None:
                            st.error("Failed to save annotation.")
                        else:
                            st.success("Annotation saved!")
                            st.rerun()

        st.write("---")

        # -------------------------
        # Upload New Image
        # -------------------------
        st.subheader("Upload New Image")

        uploaded_file = st.file_uploader(
            "Choose an image",
            type=["jpg", "jpeg", "png", "tiff", "bmp"]
        )

        if uploaded_file:
            st.info(f"Selected file: {uploaded_file.name}")

            if st.button("Upload Image"):
                with st.spinner("Uploading..."):
                    result = upload_image(patient_id, uploaded_file.read(), uploaded_file.name, token)

                if result is None:
                    st.error("Upload failed.")
                else:
                    st.success("Image uploaded successfully!")
                    st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
