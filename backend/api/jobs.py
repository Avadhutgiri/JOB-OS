from uuid import UUID

from fastapi import APIRouter, Depends, status

from backend.api.deps import get_job_service
from backend.schemas.job import JobCreate, JobRead
from backend.services.job_service import JobService

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.post("", response_model=JobRead, status_code=status.HTTP_201_CREATED)
async def create_job(payload: JobCreate, service: JobService = Depends(get_job_service)) -> JobRead:
    return await service.create_job(payload)


@router.get("", response_model=list[JobRead])
async def list_jobs(service: JobService = Depends(get_job_service)) -> list[JobRead]:
    return list(await service.list_jobs())


@router.get("/{job_id}", response_model=JobRead)
async def get_job(job_id: UUID, service: JobService = Depends(get_job_service)) -> JobRead:
    return await service.get_job(job_id)
