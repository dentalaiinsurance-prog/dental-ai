import uuid
import os

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def save_file(file_bytes, extension):
    file_id = str(uuid.uuid4())
    save_path = f"{UPLOAD_FOLDER}/{file_id}.{extension}"

    with open(save_path, "wb") as f:
        f.write(file_bytes)

    return file_id, save_path
