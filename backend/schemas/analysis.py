from __future__ import annotations

from pydantic import Field

from backend.schemas.common import StrictModel, TimestampedModel, UUIDModel


class AnalysisCreate(StrictModel):
    job_id: str
    match_score: float = Field(ge=0, le=100)
    interview_probability: float = Field(ge=0, le=1)
    priority_score: float = Field(ge=0)
    strengths: list[dict] = Field(default_factory=list)
    missing_skills: list[dict] = Field(default_factory=list)
    recommendations: list[dict] = Field(default_factory=list)


class AnalysisRead(AnalysisCreate, UUIDModel, TimestampedModel):
    pass
