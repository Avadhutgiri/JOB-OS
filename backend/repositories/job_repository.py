from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.job import Job
from backend.repositories.base import Repository
from backend.schemas.job import JobCreate


class JobRepository(Repository[Job]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def create(self, payload: JobCreate) -> Job:
        job_data = payload.model_dump(mode="json")
        if job_data.get("url") is not None:
            job_data["url"] = str(job_data["url"])
        job = Job(**job_data)
        self.session.add(job)
        await self.session.flush()
        return job

    async def list(self) -> Sequence[Job]:
        result = await self.session.execute(select(Job).order_by(Job.created_at.desc()))
        return result.scalars().all()

    async def get(self, job_id: UUID) -> Job:
        return await self.get_by_id(Job, job_id)
