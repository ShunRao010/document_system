from fastapi import FastAPI

from app.api.routes import documents, health, search
from app.core.config import get_settings
from app.core.logging import setup_logging


def create_app() -> FastAPI:
    settings = get_settings()
    setup_logging(settings.log_level)

    app = FastAPI(
        title=settings.app_name,
        debug=settings.app_debug,
    )

    app.include_router(health.router)
    app.include_router(documents.router)
    app.include_router(search.router)

    return app
