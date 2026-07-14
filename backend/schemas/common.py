from __future__ import annotations

from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class StrictModel(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", populate_by_name=True)


class UUIDModel(StrictModel):
    id: UUID


class TimestampedModel(StrictModel):
    created_at: datetime
    updated_at: datetime


class MetadataModel(StrictModel):
    metadata: dict[str, Any] = Field(default_factory=dict)
