import streamlit as st
import requests
import pandas as pd
import json

API = "http://localhost:8000"

st.set_page_config(page_title="ML Training Dashboard", layout="wide")

st.title("📊 ML Training Dashboard")
st.write("Manage dataset, train models, register versions, and activate models.")

# ---------------------------------------------------------
# Helper functions
# ---------------------------------------------------------

def api_get(path):
    return requests.get(API + path).json()

def api_post(path, payload=None):
    if payload is None:
        return requests.post(API + path).json()
    return requests.post(API + path, json=payload).json()

def api_delete(path):
    return requests.delete(API + path).json()

# ---------------------------------------------------------
# Dataset Section
# ---------------------------------------------------------

st.header("📁 Training Dataset")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Add Training Sample")

    claim_json = st.text_area("Claim JSON")
    rules_json = st.text_area("Rules JSON")
    under_json = st.text_area("Underpayments JSON")
    label = st.selectbox("Label (1 = denied, 0 = paid)", [0, 1])

    if st.button("➕ Add Sample"):
        try:
            payload = {
                "claim": json.loads(claim_json),
                "rules": json.loads(rules_json),
                "underpayments": json.loads(under_json),
                "label": label
            }
            result = api_post("/dataset/add", payload)
            st.success(result)
        except Exception as e:
            st.error(f"Invalid JSON: {e}")

with col2:
    st.subheader("Dataset Overview")
    dataset = api_get("/dataset/all")

    st.write(f"**Version:** {dataset['version']}")
    st.write(f"**Samples:** {dataset['count']}")

    if dataset["count"] > 0:
        df = pd.DataFrame(dataset["samples"])
        st.dataframe(df)

    if st.button("🗑️ Clear Dataset"):
        st.warning(api_post("/dataset/clear"))

# ---------------------------------------------------------
# Model Training Section
# ---------------------------------------------------------

st.header("🧠 Train ML Model")

if st.button("🚀 Train Model"):
    dataset = api_get("/dataset/all")
    if dataset["count"] == 0:
        st.error("Dataset is empty — add samples first.")
    else:
        samples = dataset["samples"]
        result = api_post("/denial/train", {"samples": samples})
        st.success(result)

# ---------------------------------------------------------
# Model Registry Section
# ---------------------------------------------------------

st.header("📦 Model Registry")

models = api_get("/models")

st.subheader("Registered Models")
if len(models) == 0:
    st.info("No models registered yet.")
else:
    df_models = pd.DataFrame(models)
    st.dataframe(df_models)

st.subheader("Register New Model")

model_path = st.text_input("Model file path (e.g., models/denial_model.pkl)")
training_info = st.text_area("Training Info JSON")

if st.button("📥 Register Model"):
    try:
        payload = {
            "model_path": model_path,
            "training_info": json.loads(training_info or "{}")
        }
        result = api_post("/models/register", payload)
        st.success(result)
    except Exception as e:
        st.error(f"Invalid JSON: {e}")

st.subheader("Activate Model")

version_to_activate = st.number_input("Model Version", min_value=1, step=1)

if st.button("⚡ Activate Model"):
    result = api_post(f"/models/activate/{version_to_activate}")
    st.success(result)

st.subheader("Delete Model")

version_to_delete = st.number_input("Delete Version", min_value=1, step=1)

if st.button("🗑️ Delete Model"):
    result = api_delete(f"/models/{version_to_delete}")
    st.warning(result)
