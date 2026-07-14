from collections.abc import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from backend.repositories.event_repository import EventRepository
from backend.schemas.event import EventCreate, EventRead


class EventService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.events = EventRepository(session)

    async def create_event(self, payload: EventCreate) -> EventRead:
        event = await self.events.create(payload)
        await self.session.commit()
        await self.session.refresh(event)

        # map SQLAlchemy attribute `meta` to schema field `metadata`
        event_data = {
            "id": event.id,
            "event_type": event.event_type,
            "entity_type": event.entity_type,
            "entity_id": event.entity_id,
            "metadata": event.meta,
            "timestamp": event.timestamp,
            "created_at": event.created_at,
            "updated_at": event.updated_at,
        }
        return EventRead.model_validate(event_data)

    async def list_events(self) -> Sequence[EventRead]:
        events = await self.events.list()
        result: list[EventRead] = []
        for event in events:
            event_data = {
                "id": event.id,
                "event_type": event.event_type,
                "entity_type": event.entity_type,
                "entity_id": event.entity_id,
                "metadata": event.meta,
                "timestamp": event.timestamp,
                "created_at": event.created_at,
                "updated_at": event.updated_at,
            }
            result.append(EventRead.model_validate(event_data))
        return result
