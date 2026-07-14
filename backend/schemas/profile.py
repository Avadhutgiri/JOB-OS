from __future__ import annotations

from datetime import date

from pydantic import Field, HttpUrl

from backend.schemas.common import StrictModel


class PersonalInfo(StrictModel):
    full_name: str
    headline: str
    location: str | None = None
    email: str | None = None
    phone: str | None = None
    website: HttpUrl | None = None
    linkedin: HttpUrl | None = None
    github: HttpUrl | None = None


class SkillGroup(StrictModel):
    name: str
    skills: list[str] = Field(default_factory=list)


class Project(StrictModel):
    name: str
    description: str
    url: HttpUrl | None = None
    technologies: list[str] = Field(default_factory=list)
    highlights: list[str] = Field(default_factory=list)


class Experience(StrictModel):
    company: str
    role: str
    location: str | None = None
    start_date: date
    end_date: date | None = None
    current: bool = False
    achievements: list[str] = Field(default_factory=list)


class Education(StrictModel):
    institution: str
    degree: str
    field_of_study: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    achievements: list[str] = Field(default_factory=list)


class Preferences(StrictModel):
    target_roles: list[str] = Field(default_factory=list)
    locations: list[str] = Field(default_factory=list)
    remote_preference: str | None = None
    industries: list[str] = Field(default_factory=list)
    company_sizes: list[str] = Field(default_factory=list)
    salary_min: int | None = None
    salary_max: int | None = None


class CareerProfile(StrictModel):
    personal_info: PersonalInfo
    skills: list[SkillGroup] = Field(default_factory=list)
    projects: list[Project] = Field(default_factory=list)
    experience: list[Experience] = Field(default_factory=list)
    education: list[Education] = Field(default_factory=list)
    preferences: Preferences
