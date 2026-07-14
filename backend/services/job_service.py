from collections.abc import Sequence
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from backend.repositories.analysis_repository import AnalysisRepository
from backend.repositories.application_repository import ApplicationRepository
from backend.repositories.job_repository import JobRepository
from backend.schemas.analysis import AnalysisCreate, AnalysisRead
from backend.schemas.application import ApplicationCreate, ApplicationRead
from backend.schemas.job import JobCreate, JobRead


class JobService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.jobs = JobRepository(session)
        self.analyses = AnalysisRepository(session)
        self.applications = ApplicationRepository(session)

    async def create_job(self, payload: JobCreate) -> JobRead:
        job = await self.jobs.create(payload)
        await self.session.commit()
        await self.session.refresh(job)
        return JobRead.model_validate(job, from_attributes=True)

    async def list_jobs(self) -> Sequence[JobRead]:
        jobs = await self.jobs.list()
        return [JobRead.model_validate(job, from_attributes=True) for job in jobs]

    async def get_job(self, job_id: UUID) -> JobRead:
        job = await self.jobs.get(job_id)
        return JobRead.model_validate(job, from_attributes=True)

    async def create_analysis(self, payload: AnalysisCreate) -> AnalysisRead:
        analysis = await self.analyses.create(payload)
        await self.session.commit()
        await self.session.refresh(analysis)
        return AnalysisRead.model_validate(analysis, from_attributes=True)

    async def create_application(self, payload: ApplicationCreate) -> ApplicationRead:
        application = await self.applications.create(payload)
        await self.session.commit()
        await self.session.refresh(application)
        return ApplicationRead.model_validate(application, from_attributes=True)
