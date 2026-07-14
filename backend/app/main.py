from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.api.routes import api_router
from backend.core.config import get_settings
from backend.core.logging import configure_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    app.state.settings = get_settings()
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.project_name,
        version=settings.version,
        lifespan=lifespan,
    )
    app.include_router(api_router)
    return app


app = create_app()
