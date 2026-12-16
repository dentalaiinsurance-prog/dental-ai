import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv(
    "API_URL",
    "https://dental-ai-backend-l182.onrender.com"
)

FRONTEND_URL = os.getenv(
    "FRONTEND_URL",
    "http://localhost:8501"
)