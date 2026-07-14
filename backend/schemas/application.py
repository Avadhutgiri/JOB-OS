from __future__ import annotations

from backend.schemas.common import StrictModel, TimestampedModel, UUIDModel


class ApplicationCreate(StrictModel):
    job_id: str
    status: str


class ApplicationRead(ApplicationCreate, UUIDModel, TimestampedModel):
    pass
