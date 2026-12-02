from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from logging_config import setup_logging, get_logger
from error_middleware import ErrorMiddleware
from security import SecurityMiddleware
from config import settings

# Routers
from routes.tasks_api import router as tasks_router
from routes.celery_routes import router as celery_router
from monitoring import router as monitoring_router


logger = get_logger("startup")


def create_app() -> FastAPI:
    # ============================================================
    # APP INITIALIZATION
    # ============================================================
    app = FastAPI(
        title="Automation Engine",
        description="RCM Automation Backend",
        version="1.0.0",
    )

    # ============================================================
    # LOGGING
    # ============================================================
    setup_logging()
    logger.info({
        "event": "startup",
        "environment": settings.ENV,
        "message": "Logging initialized",
    })

    # ============================================================
    # MIDDLEWARE
    # ============================================================
    app.add_middleware(ErrorMiddleware)
    app.add_middleware(SecurityMiddleware)

    # CORS (optional)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    logger.info({
        "event": "middleware",
        "message": "Security + Error middleware registered",
    })

    # ============================================================
    # ROUTERS
    # ============================================================
    app.include_router(tasks_router)
    app.include_router(celery_router)
    app.include_router(monitoring_router)

    logger.info({
        "event": "routers",
        "message": "Routers registered",
    })

    # ============================================================
    # STARTUP HOOKS
    # ============================================================
    @app.on_event("startup")
    async def on_startup():
        logger.info({
            "event": "startup_complete",
            "environment": settings.ENV,
            "message": "Automation Engine is fully initialized",
        })

    return app


# ============================================================
# APP INSTANCE
# ============================================================

app = create_app()
