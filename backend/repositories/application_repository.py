from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.application import Application
from backend.repositories.base import Repository
from backend.schemas.application import ApplicationCreate


class ApplicationRepository(Repository[Application]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def create(self, payload: ApplicationCreate) -> Application:
        application = Application(**payload.model_dump())
        self.session.add(application)
        await self.session.flush()
        return application

    async def get_by_job_id(self, job_id: UUID) -> Application | None:
        result = await self.session.execute(select(Application).where(Application.job_id == job_id))
        return result.scalar_one_or_none()
