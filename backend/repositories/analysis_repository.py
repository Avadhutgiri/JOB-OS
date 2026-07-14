from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.analysis import Analysis
from backend.repositories.base import Repository
from backend.schemas.analysis import AnalysisCreate


class AnalysisRepository(Repository[Analysis]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def create(self, payload: AnalysisCreate) -> Analysis:
        analysis = Analysis(**payload.model_dump())
        self.session.add(analysis)
        await self.session.flush()
        return analysis

    async def get_by_job_id(self, job_id: UUID) -> Analysis | None:
        result = await self.session.execute(select(Analysis).where(Analysis.job_id == job_id))
        return result.scalar_one_or_none()
