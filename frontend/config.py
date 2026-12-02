import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
)

FRONTEND_URL = os.getenv(
    "FRONTEND_URL",
    "http://localhost:8501"
)
