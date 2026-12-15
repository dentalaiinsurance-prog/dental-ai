FROM python:3.11-slim

WORKDIR /app

# Copy frontend requirements
COPY requirements.txt .

# Install all frontend dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy frontend application
COPY . .

# Streamlit port
EXPOSE 8501

# Start Streamlit
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true"]