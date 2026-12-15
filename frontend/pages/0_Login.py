import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
import requests

from config import API_URL


st.set_page_config(
    page_title="Login",
    layout="centered"
)

st.title("🔐 Login")

username = st.text_input("Username")

password = st.text_input(
    "Password",
    type="password"
)

if st.button("Login"):

    if not username or not password:
        st.warning("Please enter your username and password.")

    else:
        try:
            response = requests.post(
                f"{API_URL.rstrip('/')}/auth/login",
                params={
                    "username": username,
                    "password": password
                },
                timeout=30
            )

            if response.status_code != 200:
                st.error(
                    f"Login failed: {response.status_code} - {response.text}"
                )

            else:
                result = response.json()

                st.session_state["logged_in"] = True
                st.session_state["username"] = username
                st.session_state["user_id"] = result.get("user_id")
                st.session_state["role"] = result.get("role")
                st.session_state["clinic_id"] = result.get("clinic_id")

                if "access_token" in result:
                    st.session_state["access_token"] = result["access_token"]

                st.success(
                    f"Logged in as {username}"
                )

                st.rerun()

        except requests.exceptions.Timeout:
            st.error(
                "Login request timed out. Please try again."
            )

        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot connect to the Dental AI backend."
            )

        except requests.exceptions.RequestException as e:
            st.error(
                f"Login request failed: {e}"
            )

        except ValueError:
            st.error(
                "The server returned an invalid response."
            )