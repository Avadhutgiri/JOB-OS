from fastapi import APIRouter

from backend.api.health import router as health_router
from backend.api.jobs import router as jobs_router
from backend.api.events import router as events_router
from backend.api.profile import router as profile_router

api_router = APIRouter()
api_router.include_router(health_router)
api_router.include_router(profile_router)
api_router.include_router(jobs_router)
api_router.include_router(events_router)
