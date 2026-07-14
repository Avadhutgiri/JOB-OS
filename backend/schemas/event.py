from __future__ import annotations

from datetime import datetime, timezone
from uuid import UUID

from pydantic import Field

from backend.events.types import EntityType, EventType
from backend.schemas.common import StrictModel, TimestampedModel, UUIDModel


class EventCreate(StrictModel):
    event_type: EventType
    entity_type: EntityType
    entity_id: UUID
    metadata: dict = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class EventRead(EventCreate, UUIDModel, TimestampedModel):
    pass
