import streamlit as st

# -------------------------
# Theme Definitions
# -------------------------
LIGHT_THEME = {
    "background": "#FFFFFF",
    "text": "#000000",
    "primary": "#2E6EF7",
    "secondary": "#F0F2F6",
    "card": "#FFFFFF",
    "border": "#DDDDDD"
}

DARK_THEME = {
    "background": "#0E1117",
    "text": "#FFFFFF",
    "primary": "#4C8BFF",
    "secondary": "#1A1F27",
    "card": "#161B22",
    "border": "#2A2F36"
}

# -------------------------
# Apply Theme
# -------------------------
def apply_theme(theme):
    st.markdown(
        f"""
        <style>
            .stApp {{
                background-color: {theme['background']};
                color: {theme['text']};
            }}
            .stButton>button {{
                background-color: {theme['primary']};
                color: white;
                border-radius: 6px;
                border: none;
            }}
            .stTextInput>div>div>input {{
                background-color: {theme['secondary']};
                color: {theme['text']};
            }}
            .stDataFrame {{
                background-color: {theme['card']};
                border: 1px solid {theme['border']};
            }}
            .stSelectbox>div>div>select {{
                background-color: {theme['secondary']};
                color: {theme['text']};
            }}
        </style>
        """,
        unsafe_allow_html=True
    )

# -------------------------
# Main Page
# -------------------------
def theme_manager_page():
    st.title("🎨 Theme Settings")

    if "theme" not in st.session_state:
        st.session_state["theme"] = "light"

    mode = st.radio("Choose Theme", ["Light", "Dark"])

    if mode == "Light":
        st.session_state["theme"] = "light"
        apply_theme(LIGHT_THEME)
    else:
        st.session_state["theme"] = "dark"
        apply_theme(DARK_THEME)

    st.success(f"Theme set to {mode} mode!")
