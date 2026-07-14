from __future__ import annotations

from pydantic import Field, HttpUrl

from backend.schemas.common import StrictModel, TimestampedModel, UUIDModel


class JobCreate(StrictModel):
    company: str
    role: str
    location: str | None = None
    source: str
    url: HttpUrl | None = None
    description: str | None = None
    salary_min: int | None = Field(default=None, ge=0)
    salary_max: int | None = Field(default=None, ge=0)
    remote: bool = False


class JobRead(JobCreate, UUIDModel, TimestampedModel):
    pass
