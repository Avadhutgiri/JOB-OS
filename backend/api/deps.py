from collections.abc import AsyncIterator

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.config import get_settings
from backend.database.session import get_session
from backend.services.event_service import EventService
from backend.services.job_service import JobService
from backend.services.profile_service import ProfileService


async def session_dependency() -> AsyncIterator[AsyncSession]:
    async for session in get_session():
        yield session


async def get_job_service(session: AsyncSession = Depends(session_dependency)) -> JobService:
    return JobService(session)


async def get_event_service(session: AsyncSession = Depends(session_dependency)) -> EventService:
    return EventService(session)


def get_profile_service() -> ProfileService:
    settings = get_settings()
    return ProfileService(settings.career_profile_path)
