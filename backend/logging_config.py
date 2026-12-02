import logging
import logging.handlers
import json
import os
from datetime import datetime

LOG_DIR = os.getenv("LOG_DIR", "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# ============================================================
# JSON FORMATTER
# ============================================================

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "logger": record.name,
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        if record.exc_info:
            log_entry["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_entry)


# ============================================================
# ROTATING FILE HANDLERS
# ============================================================

def create_rotating_handler(filename: str):
    handler = logging.handlers.RotatingFileHandler(
        os.path.join(LOG_DIR, filename),
        maxBytes=5 * 1024 * 1024,  # 5 MB
        backupCount=10,
        encoding="utf-8",
    )
    handler.setFormatter(JsonFormatter())
    return handler


# ============================================================
# MAIN LOGGER CONFIG
# ============================================================

def setup_logging():
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)

    # FastAPI logs
    api_handler = create_rotating_handler("api.log")
    root_logger.addHandler(api_handler)

    # Celery worker logs
    worker_handler = create_rotating_handler("worker.log")
    logging.getLogger("celery").addHandler(worker_handler)

    # Automation pipeline logs
    pipeline_handler = create_rotating_handler("pipeline.log")
    logging.getLogger("automation").addHandler(pipeline_handler)

    # Error logs
    error_handler = create_rotating_handler("errors.log")
    error_handler.setLevel(logging.ERROR)
    root_logger.addHandler(error_handler)

    return root_logger


# ============================================================
# GET LOGGER FOR MODULES
# ============================================================

def get_logger(name: str):
    return logging.getLogger(name)


# Initialize logging when module is imported
setup_logging()
